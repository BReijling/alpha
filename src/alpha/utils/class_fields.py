from dataclasses import is_dataclass, fields as dataclass_fields
from typing import Any

from alpha.utils.is_attrs import is_attrs
from alpha.utils.is_pydantic import is_pydantic


LIFECYCLE_FIELDS = [
    "id",
    "created_at",
    "updated_at",
    "modified_at",
    "archived_at",
    "patched_at",
    "deleted_at",
    "created_by",
    "updated_by",
    "modified_by",
    "archived_by",
    "patched_by",
    "deleted_by",
]


def get_class_fields(
    obj: Any,
    exclude_lifecycle: bool = True,
    exclude_private: bool = True,
    exclude_callable: bool = True,
    exclude_embedded: bool = True,
) -> list[str]:
    """Return the list of fields defined on the given class instance.

    This function checks for dataclass fields, attrs attributes, Pydantic
    fields, and generic class attributes. A field is included if it is not a
    lifecycle field and does not start with an underscore, depending on the
    parameters.

    Parameters
    ----------
    obj
        The class instance to inspect.
    exclude_lifecycle
        Whether to exclude lifecycle fields (created_at, updated_at, etc.),
        by default True
    exclude_private
        Whether to exclude private fields (those starting with an underscore),
        by default True
    exclude_callable
        Whether to exclude callable attributes (methods), by default True
    exclude_embedded
        Whether to exclude embedded objects (dataclass instances),
        by default True

    Returns
    -------
    list[str]
        A list of field names defined on the class instance, excluding
        lifecycle and private fields if specified.
    """
    if hasattr(obj, "__dataclass_fields__"):
        fields = [field.name for field in dataclass_fields(obj)]
    elif hasattr(obj, "__attrs_attrs__"):
        fields = [field.name for field in getattr(obj, "__attrs_attrs__")]
    elif hasattr(obj, "__pydantic_fields__"):
        fields = list(getattr(obj, "__pydantic_fields__").keys())
    elif hasattr(obj, "__fields__"):
        fields = list(getattr(obj, "__fields__").keys())
    else:
        fields = list(getattr(obj, "__dict__", {}).keys())
        for cls in type(obj).__mro__:
            slots = cls.__dict__.get("__slots__", ())
            if isinstance(slots, str):
                slots = (slots,)
            fields.extend(slot for slot in slots if hasattr(obj, slot))

    # Exclude lifecycle fields
    if exclude_lifecycle:
        fields = [field for field in fields if field not in LIFECYCLE_FIELDS]

    # Exclude private fields (those starting with an underscore)
    if exclude_private:
        fields = [field for field in fields if not field.startswith("_")]

    # Exclude callable attributes (methods)
    if exclude_callable:
        fields = [
            field for field in fields if not callable(getattr(obj, field))
        ]

    # Exclude embedded objects (dataclass instances)
    if exclude_embedded:
        for field in fields[:]:
            value = getattr(obj, field)
            fields.remove(field) if (
                is_dataclass(value) or is_attrs(value) or is_pydantic(value)
            ) else None

    return fields
