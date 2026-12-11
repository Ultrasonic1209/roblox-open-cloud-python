from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avatar_asset import AvatarAsset


T = TypeVar("T", bound="PurchaseDetailsRequest")


@_attrs_define
class PurchaseDetailsRequest:
    """Request model for preview avatar endpoint

    Attributes:
        assets (list[AvatarAsset] | None | Unset): The assets in the look.
    """

    assets: list[AvatarAsset] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        assets: list[dict[str, Any]] | None | Unset
        if isinstance(self.assets, Unset):
            assets = UNSET
        elif isinstance(self.assets, list):
            assets = []
            for assets_type_0_item_data in self.assets:
                assets_type_0_item = assets_type_0_item_data.to_dict()
                assets.append(assets_type_0_item)

        else:
            assets = self.assets

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if assets is not UNSET:
            field_dict["assets"] = assets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avatar_asset import AvatarAsset  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_assets(data: object) -> list[AvatarAsset] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assets_type_0 = []
                _assets_type_0 = data
                for assets_type_0_item_data in _assets_type_0:
                    assets_type_0_item = AvatarAsset.from_dict(assets_type_0_item_data)

                    assets_type_0.append(assets_type_0_item)

                return assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AvatarAsset] | None | Unset, data)

        assets = _parse_assets(d.pop("assets", UNSET))

        purchase_details_request = cls(
            assets=assets,
        )

        return purchase_details_request
