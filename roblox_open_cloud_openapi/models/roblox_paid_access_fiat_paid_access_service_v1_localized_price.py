from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_base_price import (
        RobloxPaidAccessFiatPaidAccessServiceV1BasePrice,
    )
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_money import (
        RobloxPaidAccessFiatPaidAccessServiceV1Money,
    )


T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1LocalizedPrice")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1LocalizedPrice:
    """
    Attributes:
        country_code (None | str | Unset):
        amount (RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset):
        base_price (RobloxPaidAccessFiatPaidAccessServiceV1BasePrice | Unset):
        price_in_robux (int | Unset):
        localized_formatted_fiat_price (None | str | Unset):
    """

    country_code: None | str | Unset = UNSET
    amount: RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset = UNSET
    base_price: RobloxPaidAccessFiatPaidAccessServiceV1BasePrice | Unset = UNSET
    price_in_robux: int | Unset = UNSET
    localized_formatted_fiat_price: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        country_code: None | str | Unset
        if isinstance(self.country_code, Unset):
            country_code = UNSET
        else:
            country_code = self.country_code

        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        base_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_price, Unset):
            base_price = self.base_price.to_dict()

        price_in_robux = self.price_in_robux

        localized_formatted_fiat_price: None | str | Unset
        if isinstance(self.localized_formatted_fiat_price, Unset):
            localized_formatted_fiat_price = UNSET
        else:
            localized_formatted_fiat_price = self.localized_formatted_fiat_price

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if country_code is not UNSET:
            field_dict["countryCode"] = country_code
        if amount is not UNSET:
            field_dict["amount"] = amount
        if base_price is not UNSET:
            field_dict["basePrice"] = base_price
        if price_in_robux is not UNSET:
            field_dict["priceInRobux"] = price_in_robux
        if localized_formatted_fiat_price is not UNSET:
            field_dict["localizedFormattedFiatPrice"] = localized_formatted_fiat_price

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_base_price import (
            RobloxPaidAccessFiatPaidAccessServiceV1BasePrice,  # noqa: PLC0415
        )
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_money import (
            RobloxPaidAccessFiatPaidAccessServiceV1Money,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_country_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country_code = _parse_country_code(d.pop("countryCode", UNSET))

        _amount = d.pop("amount", UNSET)
        amount: RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = RobloxPaidAccessFiatPaidAccessServiceV1Money.from_dict(_amount)

        _base_price = d.pop("basePrice", UNSET)
        base_price: RobloxPaidAccessFiatPaidAccessServiceV1BasePrice | Unset
        if isinstance(_base_price, Unset):
            base_price = UNSET
        else:
            base_price = RobloxPaidAccessFiatPaidAccessServiceV1BasePrice.from_dict(_base_price)

        price_in_robux = d.pop("priceInRobux", UNSET)

        def _parse_localized_formatted_fiat_price(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        localized_formatted_fiat_price = _parse_localized_formatted_fiat_price(
            d.pop("localizedFormattedFiatPrice", UNSET)
        )

        roblox_paid_access_fiat_paid_access_service_v1_localized_price = cls(
            country_code=country_code,
            amount=amount,
            base_price=base_price,
            price_in_robux=price_in_robux,
            localized_formatted_fiat_price=localized_formatted_fiat_price,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_localized_price
