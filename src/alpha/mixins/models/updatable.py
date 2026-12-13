from datetime import UTC, datetime
from typing import Self, Sequence

from alpha.domain.models.base_model import BaseDomainModel
from alpha.utils.class_fields import get_class_fields


class UpdatableMixin:
    """This mixin class can be used to add an update method to domain models.

    The subclass must define the `__update_fields__` attribute or property,
    which should be a list of field names that are allowed to be updated.

    Example
    -------
    ```python
    class MyModel(BaseDomainModel, UpdatableMixin):
        __update_fields__ = ["name", "description"]
    ```
    """

    @property
    def __update_fields__(self) -> Sequence[str]:
        """Return the list of fields that can be updated.

        This property can be overridden by subclasses to specify which fields
        are allowed to be updated.

        By default, this property returns a list of all attributes of the
        instance that are considered updatable. If the object is an instance of
        a dataclass, attrs or pydantic model, it will consider the fields
        defined by those frameworks. If the object is an instance of a regular
        class, it will consider all such attributes defined on the instance.
        Private attributes, lifecycle fields, and callables are not considered
        updatable.

        Returns
        -------
        list[str]
            A list of field names that can be updated.
        """
        return get_class_fields(self)

    def update(self, obj: BaseDomainModel) -> Self:
        """Update the current instance with the values from another instance of
        itself. In order to use this method, the subclass must define the
        `__update_fields__` attribute or property, which should be a list of
        field names that are allowed to be updated.

        Additionally, if the model has a `modified_at` or `updated_at`
        attribute, it will be automatically updated to the current UTC time.

        Parameters
        ----------
        obj
            The instance to update from.

        Returns
        -------
        Self
            The updated instance.

        Raises
        ------
        TypeError
            If the provided object is not an instance of the same class.
        """
        if not isinstance(obj, self.__class__):
            raise TypeError(
                "Instance can only be updated from another instance of itself"
            )

        for _field in getattr(self, "__update_fields__"):
            setattr(self, _field, getattr(obj, _field))

        if hasattr(self, "modified_at"):
            setattr(self, "modified_at", datetime.now(tz=UTC))
        if hasattr(self, "updated_at"):
            setattr(self, "updated_at", datetime.now(tz=UTC))
        return self
