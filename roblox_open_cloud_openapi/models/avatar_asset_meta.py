from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.head_shape import HeadShape
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_position import AssetPosition
    from ..models.asset_rotation import AssetRotation
    from ..models.asset_scale import AssetScale


T = TypeVar("T", bound="AvatarAssetMeta")


@_attrs_define
class AvatarAssetMeta:
    """How the asset is layered and fitted on the avatar.

    Attributes:
        version (int | Unset):
        order (int | None | Unset):
        puffiness (float | None | Unset):
        position (AssetPosition | None | Unset): Position of the asset on the avatar.
        rotation (AssetRotation | None | Unset): Rotation of the asset on the avatar.
        scale (AssetScale | None | Unset): Scale of the asset on the avatar.
        head_shape (HeadShape | Unset): All Head Shapes that are supported with swappable Dynamic Heads.
    """

    version: int | Unset = UNSET
    order: int | None | Unset = UNSET
    puffiness: float | None | Unset = UNSET
    position: AssetPosition | None | Unset = UNSET
    rotation: AssetRotation | None | Unset = UNSET
    scale: AssetScale | None | Unset = UNSET
    head_shape: HeadShape | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.asset_position import AssetPosition  # noqa: PLC0415
        from ..models.asset_rotation import AssetRotation  # noqa: PLC0415
        from ..models.asset_scale import AssetScale  # noqa: PLC0415

        version = self.version

        order: int | None | Unset
        if isinstance(self.order, Unset):
            order = UNSET
        else:
            order = self.order

        puffiness: float | None | Unset
        if isinstance(self.puffiness, Unset):
            puffiness = UNSET
        else:
            puffiness = self.puffiness

        position: dict[str, Any] | None | Unset
        if isinstance(self.position, Unset):
            position = UNSET
        elif isinstance(self.position, AssetPosition):
            position = self.position.to_dict()
        else:
            position = self.position

        rotation: dict[str, Any] | None | Unset
        if isinstance(self.rotation, Unset):
            rotation = UNSET
        elif isinstance(self.rotation, AssetRotation):
            rotation = self.rotation.to_dict()
        else:
            rotation = self.rotation

        scale: dict[str, Any] | None | Unset
        if isinstance(self.scale, Unset):
            scale = UNSET
        elif isinstance(self.scale, AssetScale):
            scale = self.scale.to_dict()
        else:
            scale = self.scale

        head_shape: str | Unset = UNSET
        if not isinstance(self.head_shape, Unset):
            head_shape = self.head_shape.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if order is not UNSET:
            field_dict["order"] = order
        if puffiness is not UNSET:
            field_dict["puffiness"] = puffiness
        if position is not UNSET:
            field_dict["position"] = position
        if rotation is not UNSET:
            field_dict["rotation"] = rotation
        if scale is not UNSET:
            field_dict["scale"] = scale
        if head_shape is not UNSET:
            field_dict["headShape"] = head_shape

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_position import AssetPosition  # noqa: PLC0415
        from ..models.asset_rotation import AssetRotation  # noqa: PLC0415
        from ..models.asset_scale import AssetScale  # noqa: PLC0415

        d = dict(src_dict)
        version = d.pop("version", UNSET)

        def _parse_order(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        order = _parse_order(d.pop("order", UNSET))

        def _parse_puffiness(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        puffiness = _parse_puffiness(d.pop("puffiness", UNSET))

        def _parse_position(data: object) -> AssetPosition | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                position_type_1 = AssetPosition.from_dict(data)

                return position_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AssetPosition | None | Unset, data)

        position = _parse_position(d.pop("position", UNSET))

        def _parse_rotation(data: object) -> AssetRotation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rotation_type_1 = AssetRotation.from_dict(data)

                return rotation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AssetRotation | None | Unset, data)

        rotation = _parse_rotation(d.pop("rotation", UNSET))

        def _parse_scale(data: object) -> AssetScale | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scale_type_1 = AssetScale.from_dict(data)

                return scale_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AssetScale | None | Unset, data)

        scale = _parse_scale(d.pop("scale", UNSET))

        _head_shape = d.pop("headShape", UNSET)
        head_shape: HeadShape | Unset
        if isinstance(_head_shape, Unset):
            head_shape = UNSET
        else:
            head_shape = HeadShape(_head_shape)

        avatar_asset_meta = cls(
            version=version,
            order=order,
            puffiness=puffiness,
            position=position,
            rotation=rotation,
            scale=scale,
            head_shape=head_shape,
        )

        return avatar_asset_meta
