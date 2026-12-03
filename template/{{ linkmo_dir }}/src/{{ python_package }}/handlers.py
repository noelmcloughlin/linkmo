"""The handlers behind every class listing and every new record, and the serialisation
both kernels share.

The API kernel routes each class listing here, and the command line calls it directly in
local mode, so both kernels give the same answer by construction. A listing is the
envelope ``{"items", "count", "validation_errors"}``. Giving the identifier of the class
returns ``{"item": record}`` instead, with ``null`` when no record has it. A parameter the
exposure file adds, given with the identifier, asks the data source a question of its
own, such as the records related to that one, and the answer is a listing. An added
parameter marked ``x-linkmo-filter: true`` only chooses records, as a slot does, so the
answer stays one record.

When the project is writable, ``create_record`` stores one new record of an exposed class.
The datamodel validates it as it validates a record read from a file, and the answer is
``{"item": record, "stored": where}``.
"""

from __future__ import annotations

import datetime
from enum import Enum
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ValidationError

from . import settings
from .datamodel import model
from .exposure import load_exposure
from .schema import designator_slot, identifier_slot, schema_view, slot_key, subclasses
from .sources import CannotStore, RecordExists, UnknownFilter, describe, field_value, load_source, named_class


class QueryError(Exception):
    """A question the handler cannot answer, with the HTTP status that says why."""

    def __init__(self, status: int, detail: str):
        super().__init__(detail)
        self.status = status
        self.detail = detail


def jsonable(value: Any) -> Any:
    """A value with dates, enums and models turned into what JSON holds."""
    if isinstance(value, BaseModel):
        return value.model_dump(mode="json", by_alias=True, exclude_none=True)
    if isinstance(value, dict):
        return {str(k): jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, set)):
        return [jsonable(v) for v in value]
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, (datetime.date, datetime.datetime)):
        return value.isoformat()
    return value


def query_class(class_name: str, **params: Any) -> dict[str, Any]:
    """List, filter or fetch the records of one exposed class.

    ``params`` are slot names of the class, plus any parameter the exposure file adds,
    with the value a record must carry. A parameter left as None is not a filter.
    """
    exposed = load_exposure().classes.get(class_name)
    if exposed is None:
        raise QueryError(404, f"{class_name} is not exposed")
    unknown = sorted(set(params) - {p.name for p in exposed.parameters})
    if unknown:
        raise QueryError(422, f"{class_name} has no parameter named {', '.join(unknown)}")
    given = {name: value for name, value in params.items() if value is not None}
    source = load_source()
    try:
        records = source.query(class_name, **given)
    except UnknownFilter as exc:
        raise QueryError(422, str(exc)) from exc
    added = {p.name for p in exposed.parameters if not p.slot and not p.filter}
    if exposed.identifier is not None and exposed.identifier in given and not added & set(given):
        return {"item": jsonable(records[0]) if records else None}
    items = [jsonable(record) for record in records]
    errors_for = getattr(source, "errors_for", None)
    errors = errors_for(class_name) if callable(errors_for) else []
    return {"items": items, "count": len(items), "validation_errors": errors}


def _record_class(class_name: str, data: dict[str, Any]) -> str:
    """The class of a new record: the one its designator names, when that is the exposed
    class or a class below it, else the exposed class."""
    view = schema_view()
    designator = designator_slot(view, class_name)
    named = data.get(designator) if designator else None
    if not named:
        return class_name
    local = named_class(named)
    if local not in subclasses(view, class_name):
        raise QueryError(422, f"{designator}: {named!r} is not {class_name} or a class below it")
    return local


def known_identifiers(source, class_name: str) -> set[str] | None:
    """The identifiers a reference to a class may name, or None when any is accepted.

    The data holds the records of an exposed class, so a reference to that class, or to a
    class above or below it, must name one of them. Any other class is taken to be kept
    elsewhere, as the terms of an ontology are. Only an exposed class is asked for, which
    every source answers. A source may answer with identifiers in place of records.
    """
    view = schema_view()
    key = identifier_slot(view, class_name)
    holders = set(load_exposure().classes) & {*view.class_ancestors(class_name), *subclasses(view, class_name)}
    if key is None or not holders:
        return None
    found = (r if isinstance(r, str) else field_value(r, key) for holder in sorted(holders) for r in source.query(holder))
    return {str(value) for value in found if value is not None}


def _missing_references(source, class_name: str, data: dict[str, Any], own_key: str, path: str = "") -> list[str]:
    """The references in a new record that name no record the data holds.

    A slot whose range is a class holds identifiers of that class unless it is inlined,
    and an inlined record is searched in turn. ``known_identifiers`` says which references
    are checked. The record may name itself.
    """
    view = schema_view()
    classes = view.all_classes()
    problems: list[str] = []
    for slot in view.class_induced_slots(class_name):
        key = slot_key(slot)
        value = data.get(key)
        if value is None or slot.range not in classes:
            continue
        if isinstance(value, dict) and slot.multivalued:
            value = list(value.values())
        items = value if isinstance(value, list) else [value]
        for item in (i for i in items if isinstance(i, dict)):
            problems += _missing_references(source, slot.range, item, own_key, f"{path}{key}.")
        references = [i for i in items if not isinstance(i, dict)]
        known = known_identifiers(source, slot.range) if references and not view.is_inlined(slot) else None
        if known is None:
            continue
        target_key = identifier_slot(view, slot.range)
        for item in references:
            if str(item) != own_key and str(item) not in known:
                problems.append(f"{path}{key}: no {slot.range} has the {target_key} {item!r}")
    return problems


def _from_host(path: Any) -> str | None:
    """Where a record was stored, as a path from the host root when it is inside the host."""
    if path is None:
        return None
    if Path(str(path)).is_absolute() and Path(str(path)).is_relative_to(settings.HOST_ROOT):
        return Path(str(path)).relative_to(settings.HOST_ROOT).as_posix()
    return str(path)


def create_record(class_name: str, data: Any) -> dict[str, Any]:
    """Validate one new record of an exposed class and store it through the data source.

    ``data`` holds the record's slots under the keys a data file holds them by. The record
    is refused when the datamodel rejects it, when a record of its class has its
    identifier already, and when a reference in it names no record the data holds.
    """
    exposed = load_exposure().classes.get(class_name)
    if exposed is None:
        raise QueryError(404, f"{class_name} is not exposed")
    if not settings.WRITABLE:
        raise QueryError(405, f"This project stores no records; set {settings.ENV_PREFIX}_WRITABLE to change that")
    if exposed.identifier is None:
        raise QueryError(405, f"{class_name} has no identifier slot, so its records cannot be stored one by one")
    if not isinstance(data, dict):
        raise QueryError(422, f"A record of {class_name} is a mapping of its slots, not {type(data).__name__}")
    own = _record_class(class_name, data)
    try:
        record = model(own)(**data)
    except ValidationError as exc:
        raise QueryError(422, describe(exc)) from exc
    except TypeError as exc:
        raise QueryError(422, str(exc)) from exc
    plain = jsonable(record)
    key = plain.get(exposed.identifier)
    if key in (None, ""):
        raise QueryError(422, f"{exposed.identifier}: a new {class_name} needs an identifier")
    source = load_source()
    try:
        missing = _missing_references(source, own, plain, str(key))
    except UnknownFilter as exc:
        raise QueryError(422, str(exc)) from exc
    if missing:
        raise QueryError(422, "; ".join(missing))
    create = getattr(source, "create", None)
    if not callable(create):
        raise QueryError(405, "The data source stores no records")
    try:
        stored = create(own, plain)
    except RecordExists as exc:
        raise QueryError(409, str(exc)) from exc
    except CannotStore as exc:
        raise QueryError(405, str(exc)) from exc
    return {"item": plain, "stored": _from_host(stored)}
