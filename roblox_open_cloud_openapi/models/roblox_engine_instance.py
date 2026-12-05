from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_engine_instance_details import RobloxEngineInstanceDetails


T = TypeVar("T", bound="RobloxEngineInstance")


@_attrs_define
class RobloxEngineInstance:
    """Instance is the base class for all classes in the Roblox class hierarchy.

    Attributes:
        id (str | Unset): The unique identifier for an instance.
            Format: lower-case hexadecimal characters
            Example: 44b188da-ce63-2b47-02e9-c68d004b5664
        parent (str | Unset): The parent of the Instance.
            Format: lower-case hexadecimal characters
            Example: 44b188da-ce63-2b47-02e9-c68d004b5664
        name (str | Unset): A non-unique identifier of the Instance.
        details (RobloxEngineInstanceDetails | Unset): Contains instance type-specific details about a data model
            instance.
    """

    id: str | Unset = UNSET
    parent: str | Unset = UNSET
    name: str | Unset = UNSET
    details: RobloxEngineInstanceDetails | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        parent = self.parent

        name = self.name

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["Id"] = id
        if parent is not UNSET:
            field_dict["Parent"] = parent
        if name is not UNSET:
            field_dict["Name"] = name
        if details is not UNSET:
            field_dict["Details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_engine_instance_details import RobloxEngineInstanceDetails  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("Id", UNSET)

        parent = d.pop("Parent", UNSET)

        name = d.pop("Name", UNSET)

        _details = d.pop("Details", UNSET)
        details: RobloxEngineInstanceDetails | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = RobloxEngineInstanceDetails.from_dict(_details)

        roblox_engine_instance = cls(
            id=id,
            parent=parent,
            name=name,
            details=details,
        )

        return roblox_engine_instance
