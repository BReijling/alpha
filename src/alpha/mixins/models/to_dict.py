from enum import Enum
from typing import Any, cast
from uuid import UUID

from alpha.utils.class_fields import get_class_fields


class ToDictMixin:
    """This mixin provides a method to convert a domain model instance to a
    dictionary. It handles various attribute storage mechanisms and ensures
    that all relevant attributes are included in the resulting dictionary.
    """

    def to_dict(self) -> dict[str, Any]:
        """Convert the domain model instance to a dictionary.

        This method inspects the instance for various attribute storage
        mechanisms, including dataclass fields, attrs attributes, Pydantic
        fields, __dict__, and __slots__, and collects all non-private
        attributes into a dictionary.

        Returns
        -------
        dict[str, Any]
            A dictionary representation of the domain model instance.
        """
        obj: dict[str, Any] = {}

        attributes = get_class_fields(
            self,
            exclude_lifecycle=False,
            exclude_private=False,
            exclude_embedded=False,
        )

        for attr in attributes:
            if attr == "_id":
                obj[attr] = str(getattr(self, attr))
                continue
            elif attr.startswith("_"):
                continue

            attr_value = getattr(self, attr)
            if isinstance(attr_value, UUID):
                obj[attr] = str(attr_value)
            elif isinstance(attr_value, Enum):
                obj[attr] = attr_value.name
            elif isinstance(attr_value, list):
                obj[attr] = [
                    self._callable_to_dict(item)
                    for item in cast(list[Any], attr_value)
                ]
            else:
                obj[attr] = self._callable_to_dict(attr_value)
        return obj

    def _callable_to_dict(self, obj: Any) -> Any:
        """Recursively convert an object to a dictionary if it has a to_dict
        method.
        """
        if hasattr(obj, "to_dict") and callable(getattr(obj, "to_dict", None)):
            return obj.to_dict()
        return obj
