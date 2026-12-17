from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_payments_shared_v1_payout_status import RobloxPaymentsSharedV1PayoutStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money


T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1Payout")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1Payout:
    """
    Attributes:
        amount (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
        status (RobloxPaymentsSharedV1PayoutStatus | Unset):
        payout_date_time (datetime.datetime | None | Unset):
    """

    amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET
    status: RobloxPaymentsSharedV1PayoutStatus | Unset = UNSET
    payout_date_time: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount, Unset):
            amount = self.amount.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        payout_date_time: None | str | Unset
        if isinstance(self.payout_date_time, Unset):
            payout_date_time = UNSET
        elif isinstance(self.payout_date_time, datetime.datetime):
            payout_date_time = self.payout_date_time.isoformat()
        else:
            payout_date_time = self.payout_date_time

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if status is not UNSET:
            field_dict["status"] = status
        if payout_date_time is not UNSET:
            field_dict["payoutDateTime"] = payout_date_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money  # noqa: PLC0415

        d = dict(src_dict)
        _amount = d.pop("amount", UNSET)
        amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_amount, Unset):
            amount = UNSET
        else:
            amount = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(_amount)

        _status = d.pop("status", UNSET)
        status: RobloxPaymentsSharedV1PayoutStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = RobloxPaymentsSharedV1PayoutStatus(_status)

        def _parse_payout_date_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payout_date_time_type_0 = datetime.datetime.fromisoformat(data)

                return payout_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        payout_date_time = _parse_payout_date_time(d.pop("payoutDateTime", UNSET))

        roblox_marketplace_fiat_shared_v1_beta_1_payout = cls(
            amount=amount,
            status=status,
            payout_date_time=payout_date_time,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_payout
