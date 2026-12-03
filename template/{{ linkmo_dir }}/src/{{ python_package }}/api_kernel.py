"""Register the API's endpoints from the exposure file and the schema.

The API has three kinds of endpoint. A class listing, such as ``GET /dog``, is one GET per
exposed class. Its query parameters are the slots of the class, so a slot added to the
schema becomes a filter without a code change, and every listing is answered by
``handlers.query_class``. A hand operation, such as ``GET /summary``, is an OpenAPI
operation object in the exposure file's overlay, bound to the function in ``hand.py``
that its ``operationId`` names. In a writable project, a class with an identifier also
has a POST, such as ``POST /dog``, whose body is one new record for
``handlers.create_record``.

A POST needs a key. When ``<PREFIX>_API_KEY`` is set, the caller gives it in the
``X-API-Key`` header. When it is not set, every POST is refused with a 503, unless
``<PREFIX>_ALLOW_UNAUTHENTICATED_WRITES`` is ``1``, which is for a trusted network only.

FastAPI's own ``/openapi.json`` is then the API's contract, with one ``Envelope_<Class>``
component per listing that wraps the datamodel's own model of the class.
"""

from __future__ import annotations

import copy
import hmac
import importlib
import inspect
import json
import logging
import os
from typing import Any, Literal, Optional, Union

from fastapi import Body, FastAPI, HTTPException, Query, Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse, Response
from pydantic import BaseModel, Field, create_model
from starlette.concurrency import run_in_threadpool

from . import settings
from .datamodel import model
from .exposure import ExposedClass, Parameter, load_exposure
from .handlers import QueryError, create_record, jsonable, query_class

logger = logging.getLogger(__name__)

_PYTHON_TYPES = {"string": str, "integer": int, "number": float, "boolean": bool}


def _internal_error(exc: Exception, name: str) -> HTTPException:
    """Log the traceback and give the client a plain 500 that reveals nothing inside."""
    logger.exception("Unhandled exception in %s", name)
    return HTTPException(status_code=500, detail="Internal server error.")


def _is_registered(app: FastAPI, path: str, method: str) -> bool:
    """True when ``app`` already routes ``method`` on ``path``, so registering twice is safe."""
    return any(
        getattr(route, "path", None) == path and method in (getattr(route, "methods", None) or ())
        for route in app.routes
    )


def _annotation(parameter: Parameter) -> Any:
    """The type of a parameter. An enum with values becomes a ``Literal``, so that FastAPI
    answers a value outside it with a 422 and lists the values in the contract."""
    if parameter.choices:
        return Optional[Literal[parameter.choices]]
    if parameter.kind == "array":
        return Optional[list]
    if parameter.kind == "object":
        return Optional[dict]
    return Optional[_PYTHON_TYPES.get(parameter.kind, str)]


def _query_parameter(parameter: Parameter, required: bool = False) -> inspect.Parameter:
    """One keyword-only parameter of an endpoint signature. A slot whose name is not a
    Python identifier keeps its own name in the API through an alias."""
    alias = parameter.name if parameter.python_name != parameter.name else None
    default = Query(... if required else None, description=parameter.description, alias=alias)
    annotation = _annotation(parameter)
    if required:
        annotation = annotation.__args__[0]
    return inspect.Parameter(
        parameter.python_name, inspect.Parameter.KEYWORD_ONLY, annotation=annotation, default=default
    )


def envelope_model(exposed: ExposedClass) -> type[BaseModel]:
    """The response model of a class listing, for the contract.

    The body is the envelope a web UI reads: ``items``, ``count`` and ``validation_errors``
    for a listing, or ``item`` alone for a lookup by identifier. ``items`` may hold ids
    rather than records when a Python source returns them, hence the union.
    """
    record = model(exposed.name)
    return create_model(
        f"Envelope_{exposed.name}",
        __doc__=f"A listing of {exposed.name} records, or one record looked up by identifier.",
        items=(list[Union[record, str]], Field(default=[], description="The matching records")),
        count=(int, Field(default=0, description="The number of items")),
        validation_errors=(
            list[str],
            Field(default=[], description="Records in the data that the datamodel rejected"),
        ),
        item=(Optional[record], Field(default=None, description="The record named, or null")),
    )


def _class_endpoint(exposed: ExposedClass):
    names = {p.python_name: p.name for p in exposed.parameters}

    def endpoint(**kwargs: Any):
        params = {names[k]: v for k, v in kwargs.items() if v is not None}
        try:
            result = query_class(exposed.name, **params)
        except QueryError as exc:
            raise HTTPException(status_code=exc.status, detail=exc.detail) from exc
        except Exception as exc:
            raise _internal_error(exc, exposed.operation_id) from exc
        return JSONResponse(content=result)

    endpoint.__signature__ = inspect.Signature(  # type: ignore[attr-defined]
        [_query_parameter(p) for p in exposed.parameters]
    )
    endpoint.__name__ = exposed.operation_id.replace(".", "_")
    endpoint.__doc__ = exposed.description
    return endpoint


def register_class_endpoints(app: FastAPI) -> int:
    """Register one GET per exposed class and return how many were added."""
    registered = 0
    for exposed in load_exposure().classes.values():
        if _is_registered(app, exposed.path, "GET"):
            continue
        app.get(
            exposed.path,
            operation_id=exposed.operation_id,
            summary=f"List {exposed.label}",
            description=exposed.description,
            response_model=envelope_model(exposed),
            tags=["classes"],
        )(_class_endpoint(exposed))
        registered += 1
    return registered


# New records.

WRITE_KEY_HEADER = settings.WRITE_KEY_HEADER
# The name of the key in the contract's security schemes.
WRITE_KEY_SCHEME = "WriteKey"


def authorize_write(given: str | None) -> None:
    """Let a POST through when it carries the key, as the module docstring describes."""
    expected = os.environ.get(f"{settings.ENV_PREFIX}_API_KEY", "")
    if expected:
        if not given or not hmac.compare_digest(given.encode("utf-8"), expected.encode("utf-8")):
            raise HTTPException(status_code=401, detail=f"Give the API key in the {WRITE_KEY_HEADER} header.")
        return
    if os.environ.get(f"{settings.ENV_PREFIX}_ALLOW_UNAUTHENTICATED_WRITES") == "1":
        return
    raise HTTPException(
        status_code=503,
        detail=(
            f"Records are stored once {settings.ENV_PREFIX}_API_KEY is set. On a trusted network, "
            f"{settings.ENV_PREFIX}_ALLOW_UNAUTHENTICATED_WRITES=1 stores them without a key."
        ),
    )


def stored_model(exposed: ExposedClass) -> type[BaseModel]:
    """The response model of a POST, for the contract: the record and where it was stored."""
    return create_model(
        f"Stored_{exposed.name}",
        __doc__=f"A {exposed.name} record that was stored.",
        item=(model(exposed.name), Field(description="The record, as the datamodel read it")),
        stored=(Optional[str], Field(default=None, description="Where the data source stored it")),
    )


def _create_endpoint(exposed: ExposedClass):
    async def endpoint(request: Request):
        authorize_write(request.headers.get(WRITE_KEY_HEADER))
        try:
            record = json.loads(await request.body())
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=f"The body is not JSON: {exc}") from exc
        try:
            # The handler reads and writes files, so it runs off the event loop.
            result = await run_in_threadpool(create_record, exposed.name, record)
        except QueryError as exc:
            raise HTTPException(status_code=exc.status, detail=exc.detail) from exc
        except Exception as exc:
            raise _internal_error(exc, f"create_{exposed.operation_id}") from exc
        return JSONResponse(status_code=201, content=result)

    endpoint.__name__ = f"create_{exposed.operation_id}".replace(".", "_")
    return endpoint


def register_create_endpoints(app: FastAPI) -> int:
    """In a writable project, register one POST per exposed class that has an identifier,
    and return how many were added."""
    if not settings.WRITABLE:
        return 0
    registered = 0
    for exposed in load_exposure().classes.values():
        if exposed.identifier is None or _is_registered(app, exposed.path, "POST"):
            continue
        app.post(
            exposed.path,
            operation_id=f"create_{exposed.operation_id}",
            summary=f"Store a new {exposed.name}",
            description=f"Validate one {exposed.name} record with the datamodel and store it.",
            status_code=201,
            response_model=stored_model(exposed),
            responses={
                401: {"description": f"The {WRITE_KEY_HEADER} header is missing or wrong"},
                409: {"description": "A record of the class has this identifier already"},
                422: {"description": "The datamodel rejected the record, or a reference in it names no record"},
                503: {"description": "No API key is configured, so nothing is stored"},
            },
            tags=["classes"],
            openapi_extra={
                "requestBody": {
                    "required": True,
                    "content": {
                        "application/json": {"schema": {"$ref": f"#/components/schemas/{model(exposed.name).__name__}"}}
                    },
                },
                "security": [{WRITE_KEY_SCHEME: []}],
            },
        )(_create_endpoint(exposed))
        registered += 1
    return registered


# Hand operations.


def _bound_handler(operation: dict[str, Any], method: str, path: str):
    """The function the operation's ``operationId`` names, as ``hand.<function>``."""
    operation_id = operation.get("operationId", "")
    module_name, _, function_name = operation_id.rpartition(".")
    if module_name != "hand" or not function_name:
        logger.warning("%s %s needs an operationId of the form hand.<function>", method, path)
        return None, operation_id
    settings.add_module_paths()
    module = importlib.import_module(".hand", __package__)
    function = getattr(module, function_name, None)
    if function is None:
        logger.warning("hand.%s is not defined; skipping %s %s", function_name, method, path)
    return function, function_name


def _hand_query_parameters(operation: dict[str, Any]) -> tuple[list[inspect.Parameter], dict[str, str]]:
    parameters, names = [], {}
    for definition in operation.get("parameters") or ():
        if definition.get("in") != "query":
            continue
        schema = definition.get("schema") or {}
        parameter = Parameter(
            name=definition["name"],
            kind=schema.get("type", "string"),
            description=" ".join((definition.get("description") or "").split()),
            choices=tuple(schema.get("enum") or ()),
            slot=False,
        )
        names[parameter.python_name] = parameter.name
        parameters.append(_query_parameter(parameter, required=definition.get("required", False)))
    return parameters, names


def _route_options(operation: dict[str, Any]) -> dict[str, Any]:
    options: dict[str, Any] = {
        "operation_id": operation.get("operationId"),
        "summary": operation.get("summary"),
        "description": operation.get("description"),
        "tags": operation.get("tags") or ["hand"],
    }
    if "security" in operation:
        options["openapi_extra"] = {"security": operation["security"]}
    return options


async def _call(function, kwargs: dict[str, Any]) -> Any:
    result = function(**kwargs)
    if inspect.isawaitable(result):
        result = await result
    return result


def _respond(result: Any) -> Response:
    if isinstance(result, Response):
        return result
    return JSONResponse(content=jsonable_encoder(jsonable(result)))


def _hand_endpoint(function, name: str, names: dict[str, str], parameters: list[inspect.Parameter]):
    accepted = set(inspect.signature(function).parameters)

    async def endpoint(**kwargs: Any):
        arguments = {names.get(k, k): v for k, v in kwargs.items()}
        arguments = {k: v for k, v in arguments.items() if k in accepted and v is not None}
        try:
            return _respond(await _call(function, arguments))
        except QueryError as exc:
            raise HTTPException(status_code=exc.status, detail=exc.detail) from exc
        except HTTPException:
            raise
        except Exception as exc:
            raise _internal_error(exc, name) from exc

    endpoint.__signature__ = inspect.Signature(parameters)  # type: ignore[attr-defined]
    endpoint.__name__ = f"hand_{name}"
    return endpoint


def _register_hand(app: FastAPI, path: str, method: str, operation: dict[str, Any]) -> bool:
    function, name = _bound_handler(operation, method.upper(), path)
    if function is None:
        return False
    parameters, names = _hand_query_parameters(operation)
    body = ((operation.get("requestBody") or {}).get("content") or {}).get("application/json") or {}
    for prop_name, prop_schema in ((body.get("schema") or {}).get("properties") or {}).items():
        parameter = Parameter(name=prop_name, kind=prop_schema.get("type", "string"), slot=False)
        names[parameter.python_name] = prop_name
        parameters.append(
            inspect.Parameter(
                parameter.python_name,
                inspect.Parameter.KEYWORD_ONLY,
                annotation=_annotation(parameter),
                default=Body(None, description=prop_schema.get("description", "")),
            )
        )
    if "request" in inspect.signature(function).parameters:
        # A handler that reads the raw request, such as an upload, gets it as ``request``.
        parameters.append(inspect.Parameter("request", inspect.Parameter.KEYWORD_ONLY, annotation=Request))
    route = getattr(app, method.lower())
    route(path, **_route_options(operation))(_hand_endpoint(function, name, names, parameters))
    return True


def register_hand_endpoints(app: FastAPI) -> int:
    """Register the overlay's hand operations and return how many were added."""
    registered = 0
    for path, methods in load_exposure().hand_paths.items():
        for method, operation in (methods or {}).items():
            if method.lower() not in ("get", "post", "put", "delete", "patch"):
                continue
            if _is_registered(app, path, method.upper()):
                continue
            if _register_hand(app, path, method, operation or {}):
                registered += 1
    return registered


def _deep_merge(into: dict[str, Any], other: dict[str, Any]) -> None:
    for key, value in other.items():
        if isinstance(value, dict) and isinstance(into.get(key), dict):
            _deep_merge(into[key], value)
        else:
            into[key] = copy.deepcopy(value)


def publish_overlay(app: FastAPI) -> None:
    """Merge the overlay, all but its paths, into the generated contract.

    The paths are already routes. The rest, such as security schemes and shared
    responses, is added to what FastAPI builds, so the contract carries it too. A
    writable project's contract also names the key its POSTs need.
    """
    overlay: dict[str, Any] = {}
    if settings.WRITABLE:
        scheme = {"type": "apiKey", "in": "header", "name": WRITE_KEY_HEADER}
        overlay = {"components": {"securitySchemes": {WRITE_KEY_SCHEME: scheme}}}
    _deep_merge(overlay, {k: v for k, v in load_exposure().overlay.items() if k != "paths"})
    if not overlay or getattr(app, "_overlay_published", False):
        return
    original = app.openapi

    def openapi() -> dict[str, Any]:
        if app.openapi_schema is None:
            schema = original()
            _deep_merge(schema, overlay)
            app.openapi_schema = schema
        return app.openapi_schema

    app.openapi = openapi  # type: ignore[method-assign]
    app._overlay_published = True  # type: ignore[attr-defined]
