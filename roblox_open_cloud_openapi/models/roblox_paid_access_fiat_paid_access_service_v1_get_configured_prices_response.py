from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_base_price import (
        RobloxPaidAccessFiatPaidAccessServiceV1BasePrice,
    )


T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1GetConfiguredPricesResponse")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1GetConfiguredPricesResponse:
    """
    Attributes:
        prices (list[RobloxPaidAccessFiatPaidAccessServiceV1BasePrice] | None | Unset):
    """

    prices: list[RobloxPaidAccessFiatPaidAccessServiceV1BasePrice] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        prices: list[dict[str, Any]] | None | Unset
        if isinstance(self.prices, Unset):
            prices = UNSET
        elif isinstance(self.prices, list):
            prices = []
            for prices_type_0_item_data in self.prices:
                prices_type_0_item = prices_type_0_item_data.to_dict()
                prices.append(prices_type_0_item)

        else:
            prices = self.prices

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if prices is not UNSET:
            field_dict["prices"] = prices

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_base_price import (
            RobloxPaidAccessFiatPaidAccessServiceV1BasePrice,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_prices(data: object) -> list[RobloxPaidAccessFiatPaidAccessServiceV1BasePrice] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                prices_type_0 = []
                _prices_type_0 = data
                for prices_type_0_item_data in _prices_type_0:
                    prices_type_0_item = RobloxPaidAccessFiatPaidAccessServiceV1BasePrice.from_dict(
                        prices_type_0_item_data
                    )

                    prices_type_0.append(prices_type_0_item)

                return prices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RobloxPaidAccessFiatPaidAccessServiceV1BasePrice] | None | Unset, data)

        prices = _parse_prices(d.pop("prices", UNSET))

        roblox_paid_access_fiat_paid_access_service_v1_get_configured_prices_response = cls(
            prices=prices,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_get_configured_prices_response
