from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.currency_type import CurrencyType
from ..models.developer_subscription_product_type import DeveloperSubscriptionProductType
from ..models.period_type import PeriodType
from ..models.product_status_type import ProductStatusType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeveloperSubscriptionProductApiResponseModel")


@_attrs_define
class DeveloperSubscriptionProductApiResponseModel:
    """The developer subscription response model.

    Attributes:
        id (None | str | Unset): Id of the developer subscription product.
        universe_id (int | Unset): Id of the universe.
        name (None | str | Unset): Name of the developer subscription product.
        description (None | str | Unset): Description of the developer subscription product.
        image_asset_id (int | None | Unset): ImageAssetId of the developer subscription product.
        period_type (PeriodType | Unset):
        product_type (DeveloperSubscriptionProductType | Unset):
        product_status_type (ProductStatusType | Unset):
        base_price_id (None | str | Unset): Price tier of the developer subscription product.
        initial_activation_timestamp_ms (int | None | Unset): The timestamp in milliseconds the developer subscription
            product was first activated.
        created_timestamp_ms (int | Unset): The created timestamp in milliseconds for the developer subscription
            product.
        updated_timestamp_ms (int | Unset): The last updated timestamp in milliseconds for the developer subscription
            product.
        currency_type (CurrencyType | Unset):
        price_in_robux (int | None | Unset): Price in Robux of the developer subscription.
        is_regional_pricing_enabled (bool | Unset): Whether regional pricing is enabled for the developer subscription
            product.
    """

    id: None | str | Unset = UNSET
    universe_id: int | Unset = UNSET
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    image_asset_id: int | None | Unset = UNSET
    period_type: PeriodType | Unset = UNSET
    product_type: DeveloperSubscriptionProductType | Unset = UNSET
    product_status_type: ProductStatusType | Unset = UNSET
    base_price_id: None | str | Unset = UNSET
    initial_activation_timestamp_ms: int | None | Unset = UNSET
    created_timestamp_ms: int | Unset = UNSET
    updated_timestamp_ms: int | Unset = UNSET
    currency_type: CurrencyType | Unset = UNSET
    price_in_robux: int | None | Unset = UNSET
    is_regional_pricing_enabled: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        universe_id = self.universe_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        image_asset_id: int | None | Unset
        if isinstance(self.image_asset_id, Unset):
            image_asset_id = UNSET
        else:
            image_asset_id = self.image_asset_id

        period_type: int | Unset = UNSET
        if not isinstance(self.period_type, Unset):
            period_type = self.period_type.value

        product_type: int | Unset = UNSET
        if not isinstance(self.product_type, Unset):
            product_type = self.product_type.value

        product_status_type: int | Unset = UNSET
        if not isinstance(self.product_status_type, Unset):
            product_status_type = self.product_status_type.value

        base_price_id: None | str | Unset
        if isinstance(self.base_price_id, Unset):
            base_price_id = UNSET
        else:
            base_price_id = self.base_price_id

        initial_activation_timestamp_ms: int | None | Unset
        if isinstance(self.initial_activation_timestamp_ms, Unset):
            initial_activation_timestamp_ms = UNSET
        else:
            initial_activation_timestamp_ms = self.initial_activation_timestamp_ms

        created_timestamp_ms = self.created_timestamp_ms

        updated_timestamp_ms = self.updated_timestamp_ms

        currency_type: int | Unset = UNSET
        if not isinstance(self.currency_type, Unset):
            currency_type = self.currency_type.value

        price_in_robux: int | None | Unset
        if isinstance(self.price_in_robux, Unset):
            price_in_robux = UNSET
        else:
            price_in_robux = self.price_in_robux

        is_regional_pricing_enabled = self.is_regional_pricing_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if image_asset_id is not UNSET:
            field_dict["imageAssetId"] = image_asset_id
        if period_type is not UNSET:
            field_dict["periodType"] = period_type
        if product_type is not UNSET:
            field_dict["productType"] = product_type
        if product_status_type is not UNSET:
            field_dict["productStatusType"] = product_status_type
        if base_price_id is not UNSET:
            field_dict["basePriceId"] = base_price_id
        if initial_activation_timestamp_ms is not UNSET:
            field_dict["initialActivationTimestampMs"] = initial_activation_timestamp_ms
        if created_timestamp_ms is not UNSET:
            field_dict["createdTimestampMs"] = created_timestamp_ms
        if updated_timestamp_ms is not UNSET:
            field_dict["updatedTimestampMs"] = updated_timestamp_ms
        if currency_type is not UNSET:
            field_dict["currencyType"] = currency_type
        if price_in_robux is not UNSET:
            field_dict["priceInRobux"] = price_in_robux
        if is_regional_pricing_enabled is not UNSET:
            field_dict["isRegionalPricingEnabled"] = is_regional_pricing_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        universe_id = d.pop("universeId", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_image_asset_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        image_asset_id = _parse_image_asset_id(d.pop("imageAssetId", UNSET))

        _period_type = d.pop("periodType", UNSET)
        period_type: PeriodType | Unset
        if isinstance(_period_type, Unset):
            period_type = UNSET
        else:
            period_type = PeriodType(_period_type)

        _product_type = d.pop("productType", UNSET)
        product_type: DeveloperSubscriptionProductType | Unset
        if isinstance(_product_type, Unset):
            product_type = UNSET
        else:
            product_type = DeveloperSubscriptionProductType(_product_type)

        _product_status_type = d.pop("productStatusType", UNSET)
        product_status_type: ProductStatusType | Unset
        if isinstance(_product_status_type, Unset):
            product_status_type = UNSET
        else:
            product_status_type = ProductStatusType(_product_status_type)

        def _parse_base_price_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_price_id = _parse_base_price_id(d.pop("basePriceId", UNSET))

        def _parse_initial_activation_timestamp_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        initial_activation_timestamp_ms = _parse_initial_activation_timestamp_ms(
            d.pop("initialActivationTimestampMs", UNSET)
        )

        created_timestamp_ms = d.pop("createdTimestampMs", UNSET)

        updated_timestamp_ms = d.pop("updatedTimestampMs", UNSET)

        _currency_type = d.pop("currencyType", UNSET)
        currency_type: CurrencyType | Unset
        if isinstance(_currency_type, Unset):
            currency_type = UNSET
        else:
            currency_type = CurrencyType(_currency_type)

        def _parse_price_in_robux(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_in_robux = _parse_price_in_robux(d.pop("priceInRobux", UNSET))

        is_regional_pricing_enabled = d.pop("isRegionalPricingEnabled", UNSET)

        developer_subscription_product_api_response_model = cls(
            id=id,
            universe_id=universe_id,
            name=name,
            description=description,
            image_asset_id=image_asset_id,
            period_type=period_type,
            product_type=product_type,
            product_status_type=product_status_type,
            base_price_id=base_price_id,
            initial_activation_timestamp_ms=initial_activation_timestamp_ms,
            created_timestamp_ms=created_timestamp_ms,
            updated_timestamp_ms=updated_timestamp_ms,
            currency_type=currency_type,
            price_in_robux=price_in_robux,
            is_regional_pricing_enabled=is_regional_pricing_enabled,
        )

        return developer_subscription_product_api_response_model
