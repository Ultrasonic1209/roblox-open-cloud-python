from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_money import (
        RobloxPaidAccessFiatPaidAccessServiceV1Money,
    )


T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1BasePrice")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1BasePrice:
    """
    Attributes:
        id (None | str | Unset):
        amount (RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset):
        payout_amount (RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset):
        payout_percentage (int | Unset):
        has_payout_percentage (bool | Unset):
    """

    id: None | str | Unset = UNSET
    amount: RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset = UNSET
    payout_amount: RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset = UNSET
    payout_percentage: int | Unset = UNSET
    has_payout_percentage: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        payout_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payout_amount, Unset):
            payout_amount = self.payout_amount.to_dict()

        payout_percentage = self.payout_percentage

        has_payout_percentage = self.has_payout_percentage

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if amount is not UNSET:
            field_dict["amount"] = amount
        if payout_amount is not UNSET:
            field_dict["payoutAmount"] = payout_amount
        if payout_percentage is not UNSET:
            field_dict["payoutPercentage"] = payout_percentage
        if has_payout_percentage is not UNSET:
            field_dict["hasPayoutPercentage"] = has_payout_percentage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_money import (
            RobloxPaidAccessFiatPaidAccessServiceV1Money,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        _amount = d.pop("amount", UNSET)
        amount: RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = RobloxPaidAccessFiatPaidAccessServiceV1Money.from_dict(_amount)

        _payout_amount = d.pop("payoutAmount", UNSET)
        payout_amount: RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset
        if isinstance(_payout_amount, Unset):
            payout_amount = UNSET
        else:
            payout_amount = RobloxPaidAccessFiatPaidAccessServiceV1Money.from_dict(_payout_amount)

        payout_percentage = d.pop("payoutPercentage", UNSET)

        has_payout_percentage = d.pop("hasPayoutPercentage", UNSET)

        roblox_paid_access_fiat_paid_access_service_v1_base_price = cls(
            id=id,
            amount=amount,
            payout_amount=payout_amount,
            payout_percentage=payout_percentage,
            has_payout_percentage=has_payout_percentage,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_base_price
