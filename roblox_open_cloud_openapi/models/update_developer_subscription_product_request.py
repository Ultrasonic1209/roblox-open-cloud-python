from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.currency_type import CurrencyType
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateDeveloperSubscriptionProductRequest")


@_attrs_define
class UpdateDeveloperSubscriptionProductRequest:
    """UpdateDeveloperSubscriptionProductRequest

    Attributes:
        description (None | str | Unset): Description of the developer subscription product.
        currency_type (CurrencyType | None | Unset): Currency type of the developer subscription. Used when switching
            the currently supported currency types.
            This field is to control what new users will use to purchase the developer subscription product. Existing
            subscriptions
            will be using the payment method they chose when they purchased the developer subscription product.
        price_in_robux (int | None | Unset): Price in Robux of the developer subscription. Required when switching to
            Robux currency type for the first time.
            Only applicable when currencyType is specified and is changing to Robux.
            Specifying a price in Robux when currencyType is not specified will result in an error, as price changes are not
            allowed.
        base_price_id (None | str | Unset): Base Price ID for Fiat pricing. Used when switching to Fiat currency type or
            for transitions from Robux.
            Only applicable when currencyType is specified and is changing to Fiat.
            Specifying a base price id when currencyType is not specified will result in an error, as base price id changes
            are not allowed.
    """

    description: None | str | Unset = UNSET
    currency_type: CurrencyType | None | Unset = UNSET
    price_in_robux: int | None | Unset = UNSET
    base_price_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        currency_type: int | None | Unset
        if isinstance(self.currency_type, Unset):
            currency_type = UNSET
        elif isinstance(self.currency_type, CurrencyType):
            currency_type = self.currency_type.value
        else:
            currency_type = self.currency_type

        price_in_robux: int | None | Unset
        if isinstance(self.price_in_robux, Unset):
            price_in_robux = UNSET
        else:
            price_in_robux = self.price_in_robux

        base_price_id: None | str | Unset
        if isinstance(self.base_price_id, Unset):
            base_price_id = UNSET
        else:
            base_price_id = self.base_price_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if currency_type is not UNSET:
            field_dict["currencyType"] = currency_type
        if price_in_robux is not UNSET:
            field_dict["priceInRobux"] = price_in_robux
        if base_price_id is not UNSET:
            field_dict["basePriceId"] = base_price_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_currency_type(data: object) -> CurrencyType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                currency_type_type_1 = CurrencyType(data)

                return currency_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CurrencyType | None | Unset, data)

        currency_type = _parse_currency_type(d.pop("currencyType", UNSET))

        def _parse_price_in_robux(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_in_robux = _parse_price_in_robux(d.pop("priceInRobux", UNSET))

        def _parse_base_price_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_price_id = _parse_base_price_id(d.pop("basePriceId", UNSET))

        update_developer_subscription_product_request = cls(
            description=description,
            currency_type=currency_type,
            price_in_robux=price_in_robux,
            base_price_id=base_price_id,
        )

        return update_developer_subscription_product_request
