from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avatar_asset_meta import AvatarAssetMeta


T = TypeVar("T", bound="LookBundleItem")


@_attrs_define
class LookBundleItem:
    """This represents the individual assets that are part of a bundle which is included in a look.

    Attributes:
        id (int | Unset):
        asset_type (int | Unset):
        is_included (bool | Unset):
        meta (AvatarAssetMeta | None | Unset): How the asset is layered and fitted on the avatar.
        supports_head_shapes (bool | None | Unset):
    """

    id: int | Unset = UNSET
    asset_type: int | Unset = UNSET
    is_included: bool | Unset = UNSET
    meta: AvatarAssetMeta | None | Unset = UNSET
    supports_head_shapes: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.avatar_asset_meta import AvatarAssetMeta  # noqa: PLC0415

        id = self.id

        asset_type = self.asset_type

        is_included = self.is_included

        meta: dict[str, Any] | None | Unset
        if isinstance(self.meta, Unset):
            meta = UNSET
        elif isinstance(self.meta, AvatarAssetMeta):
            meta = self.meta.to_dict()
        else:
            meta = self.meta

        supports_head_shapes: bool | None | Unset
        if isinstance(self.supports_head_shapes, Unset):
            supports_head_shapes = UNSET
        else:
            supports_head_shapes = self.supports_head_shapes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if asset_type is not UNSET:
            field_dict["assetType"] = asset_type
        if is_included is not UNSET:
            field_dict["isIncluded"] = is_included
        if meta is not UNSET:
            field_dict["meta"] = meta
        if supports_head_shapes is not UNSET:
            field_dict["supportsHeadShapes"] = supports_head_shapes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avatar_asset_meta import AvatarAssetMeta  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        asset_type = d.pop("assetType", UNSET)

        is_included = d.pop("isIncluded", UNSET)

        def _parse_meta(data: object) -> AvatarAssetMeta | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                meta_type_1 = AvatarAssetMeta.from_dict(data)

                return meta_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AvatarAssetMeta | None | Unset, data)

        meta = _parse_meta(d.pop("meta", UNSET))

        def _parse_supports_head_shapes(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        supports_head_shapes = _parse_supports_head_shapes(d.pop("supportsHeadShapes", UNSET))

        look_bundle_item = cls(
            id=id,
            asset_type=asset_type,
            is_included=is_included,
            meta=meta,
            supports_head_shapes=supports_head_shapes,
        )

        return look_bundle_item
