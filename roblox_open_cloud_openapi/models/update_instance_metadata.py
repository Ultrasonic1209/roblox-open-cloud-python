from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UpdateInstanceMetadata")


@_attrs_define
class UpdateInstanceMetadata:
    """Represents metadata about the long-running operation corresponding to a
    UpdateInstance request.

    This is the type of the `Operation.metadata` field in the response to
    `GetOperation` requests for UpdateInstance operations.

    """

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        update_instance_metadata = cls()

        return update_instance_metadata
