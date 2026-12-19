from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_paid_access_fiat_paid_access_service_v1_refund_eligibility_status import (
    RobloxPaidAccessFiatPaidAccessServiceV1RefundEligibilityStatus,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1GetRefundEligibilityResponse")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1GetRefundEligibilityResponse:
    """
    Attributes:
        status (RobloxPaidAccessFiatPaidAccessServiceV1RefundEligibilityStatus | Unset):
        purchase_time (datetime.datetime | None | Unset):
        eligibility_period_in_hours (int | Unset):
    """

    status: RobloxPaidAccessFiatPaidAccessServiceV1RefundEligibilityStatus | Unset = UNSET
    purchase_time: datetime.datetime | None | Unset = UNSET
    eligibility_period_in_hours: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        purchase_time: None | str | Unset
        if isinstance(self.purchase_time, Unset):
            purchase_time = UNSET
        elif isinstance(self.purchase_time, datetime.datetime):
            purchase_time = self.purchase_time.isoformat()
        else:
            purchase_time = self.purchase_time

        eligibility_period_in_hours = self.eligibility_period_in_hours

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if purchase_time is not UNSET:
            field_dict["purchaseTime"] = purchase_time
        if eligibility_period_in_hours is not UNSET:
            field_dict["eligibilityPeriodInHours"] = eligibility_period_in_hours

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: RobloxPaidAccessFiatPaidAccessServiceV1RefundEligibilityStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = RobloxPaidAccessFiatPaidAccessServiceV1RefundEligibilityStatus(_status)

        def _parse_purchase_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                purchase_time_type_0 = datetime.datetime.fromisoformat(data)

                return purchase_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        purchase_time = _parse_purchase_time(d.pop("purchaseTime", UNSET))

        eligibility_period_in_hours = d.pop("eligibilityPeriodInHours", UNSET)

        roblox_paid_access_fiat_paid_access_service_v1_get_refund_eligibility_response = cls(
            status=status,
            purchase_time=purchase_time,
            eligibility_period_in_hours=eligibility_period_in_hours,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_get_refund_eligibility_response
