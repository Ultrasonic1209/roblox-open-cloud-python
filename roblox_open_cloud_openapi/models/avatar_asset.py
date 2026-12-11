from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avatar_asset_meta import AvatarAssetMeta


T = TypeVar("T", bound="AvatarAsset")


@_attrs_define
class AvatarAsset:
    """Represents an asset that can be equipped on an avatar.

    Attributes:
        id (int | Unset): The asset ID.
        bundle_id (int | None | Unset): If the asset comes from a bundle, this field refers to its parent bundle.
        meta (AvatarAssetMeta | None | Unset): Metadata for each asset. It uses Order, Version, Puffiness,
            while it doesn't use Position, Rotation, Scale.
    """

    id: int | Unset = UNSET
    bundle_id: int | None | Unset = UNSET
    meta: AvatarAssetMeta | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.avatar_asset_meta import AvatarAssetMeta  # noqa: PLC0415

        id = self.id

        bundle_id: int | None | Unset
        if isinstance(self.bundle_id, Unset):
            bundle_id = UNSET
        else:
            bundle_id = self.bundle_id

        meta: dict[str, Any] | None | Unset
        if isinstance(self.meta, Unset):
            meta = UNSET
        elif isinstance(self.meta, AvatarAssetMeta):
            meta = self.meta.to_dict()
        else:
            meta = self.meta

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if bundle_id is not UNSET:
            field_dict["bundleId"] = bundle_id
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avatar_asset_meta import AvatarAssetMeta  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_bundle_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bundle_id = _parse_bundle_id(d.pop("bundleId", UNSET))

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

        avatar_asset = cls(
            id=id,
            bundle_id=bundle_id,
            meta=meta,
        )

        return avatar_asset
