from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_engine_instance import RobloxEngineInstance


T = TypeVar("T", bound="Instance")


@_attrs_define
class Instance:
    """Represents a data model instance.

    Attributes:
        path (str | Unset): The resource path of the instance.

            Format: `universes/{universe_id}/places/{place_id}/instances/{instance_id}` Example:
            universes/123/places/123/instances/0123456789abcdef0123456789abcdef.
        has_children (bool | Unset): whether the instance has any children instance
        engine_instance (RobloxEngineInstance | Unset): Instance is the base class for all classes in the Roblox class
            hierarchy.
    """

    path: str | Unset = UNSET
    has_children: bool | Unset = UNSET
    engine_instance: RobloxEngineInstance | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        has_children = self.has_children

        engine_instance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.engine_instance, Unset):
            engine_instance = self.engine_instance.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if path is not UNSET:
            field_dict["path"] = path
        if has_children is not UNSET:
            field_dict["hasChildren"] = has_children
        if engine_instance is not UNSET:
            field_dict["engineInstance"] = engine_instance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_engine_instance import RobloxEngineInstance  # noqa: PLC0415

        d = dict(src_dict)
        path = d.pop("path", UNSET)

        has_children = d.pop("hasChildren", UNSET)

        _engine_instance = d.pop("engineInstance", UNSET)
        engine_instance: RobloxEngineInstance | Unset
        if isinstance(_engine_instance, Unset):
            engine_instance = UNSET
        else:
            engine_instance = RobloxEngineInstance.from_dict(_engine_instance)

        instance = cls(
            path=path,
            has_children=has_children,
            engine_instance=engine_instance,
        )

        return instance
