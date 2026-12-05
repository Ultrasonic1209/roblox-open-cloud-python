from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ListInstanceChildrenMetadata")


@_attrs_define
class ListInstanceChildrenMetadata:
    """Represents metadata about the long-running operation corresponding to a
    ListInstanceChildren request.

    This is the type of the `Operation.metadata` field in the response to
    `GetOperation` requests for ListInstanceChildren operations.

    """

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        list_instance_children_metadata = cls()

        return list_instance_children_metadata
