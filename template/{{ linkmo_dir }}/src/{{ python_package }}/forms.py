"""A form schema for each class that stores records, read from the LinkML schema.

A web form needs more of a class than its datamodel's JSON Schema gives: the slots in an
order a person fills them in, no union with null for an optional slot, and the records a
reference may name. This module builds that as plain JSON Schema from SchemaView, so that
any form library that draws JSON Schema can draw it. A writable project serves it at
``/forms/<command>.json``, and its form page and any other web UI read it there.

A record that satisfies a form is what ``handlers.create_record`` takes, with two
differences. The designator slot is left out, because the datamodel fills it in with
the class. A reference offers the identifiers the data holds now, and the handler checks
them again when the record arrives.
"""

from __future__ import annotations

from typing import Any

from linkml_runtime.linkml_model.meta import SlotDefinition

from .exposure import ExposedClass, load_exposure
from .handlers import known_identifiers
from .schema import identifier_slot, schema_view, slot_key
from .sources import load_source

# LinkML types by the root of their typeof chain. Every other type is a string.
_JSON_TYPES: dict[str, dict[str, Any]] = {
    "integer": {"type": "integer"},
    "float": {"type": "number"},
    "double": {"type": "number"},
    "decimal": {"type": "number"},
    "boolean": {"type": "boolean"},
    "date": {"type": "string", "format": "date"},
    "datetime": {"type": "string", "format": "datetime-local"},
}


def _text(value: str | None) -> str:
    return " ".join((value or "").split())


def _value_schema(slot: SlotDefinition, seen: tuple[str, ...]) -> dict[str, Any]:
    """The schema of one value of a slot: an enum, a nested record, a reference or a type."""
    view = schema_view()
    enums, classes = view.all_enums(), view.all_classes()
    if slot.range in enums:
        values = list(enums[slot.range].permissible_values)
        return {"type": "string", "enum": values} if values else {"type": "string"}
    if slot.range in classes:
        if not view.class_induced_slots(slot.range):
            # A class without slots, such as linkml:Any, takes any value.
            return {}
        if view.is_inlined(slot):
            # A class that holds itself is drawn once, then left open.
            return {"type": "object"} if slot.range in seen else class_form(slot.range, seen)
        known = known_identifiers(load_source(), slot.range)
        return {"type": "string", "enum": sorted(known)} if known else {"type": "string"}
    schema = dict(_JSON_TYPES.get(view.type_ancestors(slot.range)[-1] if slot.range in view.all_types() else "", {"type": "string"}))
    if slot.pattern:
        schema["pattern"] = slot.pattern
    if slot.minimum_value is not None:
        schema["minimum"] = slot.minimum_value
    if slot.maximum_value is not None:
        schema["maximum"] = slot.maximum_value
    return schema


def _slot_schema(slot: SlotDefinition, seen: tuple[str, ...]) -> dict[str, Any]:
    view = schema_view()
    schema = _value_schema(slot, seen)
    if slot.multivalued:
        keyed = (
            slot.range in view.all_classes()
            and view.is_inlined(slot)
            and not slot.inlined_as_list
            and identifier_slot(view, slot.range) is not None
        )
        if keyed:
            # Records inlined as a dictionary are keyed by their identifiers.
            schema = {"type": "object", "additionalProperties": schema}
        else:
            schema = {"type": "array", "items": schema}
            if "enum" in schema["items"]:
                schema["uniqueItems"] = True
    schema["title"] = slot.title or slot_key(slot).replace("_", " ")
    if slot.description:
        schema["description"] = _text(slot.description)
    return schema


def _positions(class_name: str) -> dict[str, int]:
    """Where each slot of a class comes in its form: the slots of the topmost class first,
    then each class below it in turn, so that a name comes before a detail."""
    view = schema_view()
    names: dict[str, None] = {}
    for ancestor in reversed(view.class_ancestors(class_name)):
        names.update(dict.fromkeys(view.class_slots(ancestor, direct=True)))
    return {name: 1000 + index for index, name in enumerate(names)}


def class_form(class_name: str, seen: tuple[str, ...] = ()) -> dict[str, Any]:
    """The form schema of a class: one property per slot, the identifier first, then the
    others by rank where the schema gives one, else from the topmost class down."""
    view = schema_view()
    definition = view.get_class(class_name)
    positions = _positions(class_name)
    properties: dict[str, Any] = {}
    required: list[str] = []
    for slot in view.class_induced_slots(class_name):
        if slot.designates_type:
            continue
        schema = _slot_schema(slot, (*seen, class_name))
        position = slot.rank if slot.rank is not None else positions.get(slot.name, 2000)
        schema["propertyOrder"] = 0 if slot.identifier else position
        properties[slot_key(slot)] = schema
        if slot.required or slot.identifier:
            required.append(slot_key(slot))
    ordered = dict(sorted(properties.items(), key=lambda item: item[1]["propertyOrder"]))
    form: dict[str, Any] = {
        "type": "object",
        "title": definition.title or class_name,
        "properties": ordered,
        "required": required,
        "additionalProperties": False,
    }
    if definition.description:
        form["description"] = _text(definition.description)
    return form


def stored_classes() -> list[ExposedClass]:
    """The exposed classes a record can be stored in: those with an identifier."""
    return [c for c in load_exposure().classes.values() if c.identifier is not None]


def form_index() -> list[dict[str, Any]]:
    """One entry per class that stores records, for a page that offers a form for each."""
    return [
        {
            "key": c.scope,
            "path": c.path,
            "label": c.label,
            "class": c.name,
            "identifier": c.identifier,
            "form": f"/forms/{c.scope}.json",
        }
        for c in stored_classes()
    ]
