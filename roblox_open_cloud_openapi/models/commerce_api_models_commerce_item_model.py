from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.commerce_common_enums_merchant_type import CommerceCommonEnumsMerchantType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_common_models_money import CommerceCommonModelsMoney


T = TypeVar("T", bound="CommerceApiModelsCommerceItemModel")


@_attrs_define
class CommerceApiModelsCommerceItemModel:
    """Model for a commerce item.

    Attributes:
        id (None | str | Unset): Id of the commerce item.
        merchant_type (CommerceCommonEnumsMerchantType | Unset):
        merchant_item_id (None | str | Unset): The merchant's identifier for the commerce item.
        merchant_item_display_name (None | str | Unset): The merchant's display name for the commerce item.
        merchant_item_description (None | str | Unset): The merchant's description for the commerce item.
        default_image_asset_id (int | None | Unset): THe default image asset ID for the commerce item.
        last_synced_price (CommerceCommonModelsMoney | None | Unset): The commerce item's price last synced from the
            merchant.
        variant_count (int | Unset): Number of variants for this item.
        default_image_source_url (None | str | Unset): THe default image source url for the commerce item.
    """

    id: None | str | Unset = UNSET
    merchant_type: CommerceCommonEnumsMerchantType | Unset = UNSET
    merchant_item_id: None | str | Unset = UNSET
    merchant_item_display_name: None | str | Unset = UNSET
    merchant_item_description: None | str | Unset = UNSET
    default_image_asset_id: int | None | Unset = UNSET
    last_synced_price: CommerceCommonModelsMoney | None | Unset = UNSET
    variant_count: int | Unset = UNSET
    default_image_source_url: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.commerce_common_models_money import CommerceCommonModelsMoney  # noqa: PLC0415

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        merchant_type: int | Unset = UNSET
        if not isinstance(self.merchant_type, Unset):
            merchant_type = self.merchant_type.value

        merchant_item_id: None | str | Unset
        if isinstance(self.merchant_item_id, Unset):
            merchant_item_id = UNSET
        else:
            merchant_item_id = self.merchant_item_id

        merchant_item_display_name: None | str | Unset
        if isinstance(self.merchant_item_display_name, Unset):
            merchant_item_display_name = UNSET
        else:
            merchant_item_display_name = self.merchant_item_display_name

        merchant_item_description: None | str | Unset
        if isinstance(self.merchant_item_description, Unset):
            merchant_item_description = UNSET
        else:
            merchant_item_description = self.merchant_item_description

        default_image_asset_id: int | None | Unset
        if isinstance(self.default_image_asset_id, Unset):
            default_image_asset_id = UNSET
        else:
            default_image_asset_id = self.default_image_asset_id

        last_synced_price: dict[str, Any] | None | Unset
        if isinstance(self.last_synced_price, Unset):
            last_synced_price = UNSET
        elif isinstance(self.last_synced_price, CommerceCommonModelsMoney):
            last_synced_price = self.last_synced_price.to_dict()
        else:
            last_synced_price = self.last_synced_price

        variant_count = self.variant_count

        default_image_source_url: None | str | Unset
        if isinstance(self.default_image_source_url, Unset):
            default_image_source_url = UNSET
        else:
            default_image_source_url = self.default_image_source_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if merchant_type is not UNSET:
            field_dict["merchantType"] = merchant_type
        if merchant_item_id is not UNSET:
            field_dict["merchantItemId"] = merchant_item_id
        if merchant_item_display_name is not UNSET:
            field_dict["merchantItemDisplayName"] = merchant_item_display_name
        if merchant_item_description is not UNSET:
            field_dict["merchantItemDescription"] = merchant_item_description
        if default_image_asset_id is not UNSET:
            field_dict["defaultImageAssetId"] = default_image_asset_id
        if last_synced_price is not UNSET:
            field_dict["lastSyncedPrice"] = last_synced_price
        if variant_count is not UNSET:
            field_dict["variantCount"] = variant_count
        if default_image_source_url is not UNSET:
            field_dict["defaultImageSourceUrl"] = default_image_source_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_common_models_money import CommerceCommonModelsMoney  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        _merchant_type = d.pop("merchantType", UNSET)
        merchant_type: CommerceCommonEnumsMerchantType | Unset
        if isinstance(_merchant_type, Unset):
            merchant_type = UNSET
        else:
            merchant_type = CommerceCommonEnumsMerchantType(_merchant_type)

        def _parse_merchant_item_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        merchant_item_id = _parse_merchant_item_id(d.pop("merchantItemId", UNSET))

        def _parse_merchant_item_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        merchant_item_display_name = _parse_merchant_item_display_name(d.pop("merchantItemDisplayName", UNSET))

        def _parse_merchant_item_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        merchant_item_description = _parse_merchant_item_description(d.pop("merchantItemDescription", UNSET))

        def _parse_default_image_asset_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_image_asset_id = _parse_default_image_asset_id(d.pop("defaultImageAssetId", UNSET))

        def _parse_last_synced_price(data: object) -> CommerceCommonModelsMoney | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_synced_price_type_1 = CommerceCommonModelsMoney.from_dict(data)

                return last_synced_price_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceCommonModelsMoney | None | Unset, data)

        last_synced_price = _parse_last_synced_price(d.pop("lastSyncedPrice", UNSET))

        variant_count = d.pop("variantCount", UNSET)

        def _parse_default_image_source_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_image_source_url = _parse_default_image_source_url(d.pop("defaultImageSourceUrl", UNSET))

        commerce_api_models_commerce_item_model = cls(
            id=id,
            merchant_type=merchant_type,
            merchant_item_id=merchant_item_id,
            merchant_item_display_name=merchant_item_display_name,
            merchant_item_description=merchant_item_description,
            default_image_asset_id=default_image_asset_id,
            last_synced_price=last_synced_price,
            variant_count=variant_count,
            default_image_source_url=default_image_source_url,
        )

        return commerce_api_models_commerce_item_model
