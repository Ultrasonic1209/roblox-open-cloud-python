from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetScale")


@_attrs_define
class AssetScale:
    """Scale of the asset on the avatar.

    Attributes:
        scale (float | Unset):
        x (float | Unset):
        y (float | Unset):
        z (float | Unset):
    """

    scale: float | Unset = UNSET
    x: float | Unset = UNSET
    y: float | Unset = UNSET
    z: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        scale = self.scale

        x = self.x

        y = self.y

        z = self.z

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if scale is not UNSET:
            field_dict["scale"] = scale
        if x is not UNSET:
            field_dict["x"] = x
        if y is not UNSET:
            field_dict["y"] = y
        if z is not UNSET:
            field_dict["z"] = z

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        scale = d.pop("scale", UNSET)

        x = d.pop("x", UNSET)

        y = d.pop("y", UNSET)

        z = d.pop("z", UNSET)

        asset_scale = cls(
            scale=scale,
            x=x,
            y=y,
            z=z,
        )

        return asset_scale
