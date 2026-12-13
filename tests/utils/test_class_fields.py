from dataclasses import dataclass

from alpha.utils.class_fields import get_class_fields
from attrs import define
from pydantic import BaseModel


def test_get_class_fields_native():
    @dataclass
    class DataclassExample:
        name: str = "test"

    class MyClass:
        def __init__(self):
            self.name = "test"
            self._private = "private"
            self.callable = lambda x: x
            self.dataclass = DataclassExample()
            self.archived_at = "archived"
            self.patched_at = "patched"
            self.archived_by = "archived_by"
            self.patched_by = "patched_by"

    obj = MyClass()
    assert get_class_fields(obj) == ["name"]
    assert get_class_fields(obj, exclude_private=False) == ["name", "_private"]
    assert get_class_fields(obj, exclude_lifecycle=False) == [
        "name",
        "archived_at",
        "patched_at",
        "archived_by",
        "patched_by",
    ]
    assert get_class_fields(
        obj, exclude_callable=False, exclude_embedded=False
    ) == [
        "name",
        "callable",
        "dataclass",
    ]


def test_get_class_fields_dataclass():
    @dataclass
    class MyClass:
        name: str
        _private: str

    obj = MyClass(name="test", _private="private")
    assert get_class_fields(obj) == ["name"]
    assert get_class_fields(obj, exclude_private=False) == ["name", "_private"]


def test_get_class_fields_attrs():
    @define
    class MyClass:
        name: str

    obj = MyClass(name="test")
    assert get_class_fields(obj) == ["name"]


def test_get_class_fields_pydantic():
    class MyClass(BaseModel):
        name: str
        _private: str

    obj = MyClass(name="test", _private="private")
    assert get_class_fields(obj) == ["name"]
