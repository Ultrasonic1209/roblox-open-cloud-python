from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_decimal import RobloxMarketplaceFiatSharedV1Beta1Decimal


T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1Money")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1Money:
    """
    Attributes:
        currency_code (None | str | Unset):
        quantity (RobloxMarketplaceFiatSharedV1Beta1Decimal | Unset):
    """

    currency_code: None | str | Unset = UNSET
    quantity: RobloxMarketplaceFiatSharedV1Beta1Decimal | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        currency_code: None | str | Unset
        if isinstance(self.currency_code, Unset):
            currency_code = UNSET
        else:
            currency_code = self.currency_code

        quantity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quantity, Unset):
            quantity = self.quantity.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_decimal import RobloxMarketplaceFiatSharedV1Beta1Decimal  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_currency_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_code = _parse_currency_code(d.pop("currencyCode", UNSET))

        _quantity = d.pop("quantity", UNSET)
        quantity: RobloxMarketplaceFiatSharedV1Beta1Decimal | Unset
        if isinstance(_quantity, Unset):
            quantity = UNSET
        else:
            quantity = RobloxMarketplaceFiatSharedV1Beta1Decimal.from_dict(_quantity)

        roblox_marketplace_fiat_shared_v1_beta_1_money = cls(
            currency_code=currency_code,
            quantity=quantity,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_money
