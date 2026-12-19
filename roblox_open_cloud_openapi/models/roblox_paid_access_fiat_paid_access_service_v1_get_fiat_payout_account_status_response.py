from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_paid_access_fiat_paid_access_service_v1_fiat_payout_account_status import (
    RobloxPaidAccessFiatPaidAccessServiceV1FiatPayoutAccountStatus,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse:
    """
    Attributes:
        account_status (RobloxPaidAccessFiatPaidAccessServiceV1FiatPayoutAccountStatus | Unset):
    """

    account_status: RobloxPaidAccessFiatPaidAccessServiceV1FiatPayoutAccountStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        account_status: str | Unset = UNSET
        if not isinstance(self.account_status, Unset):
            account_status = self.account_status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if account_status is not UNSET:
            field_dict["accountStatus"] = account_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _account_status = d.pop("accountStatus", UNSET)
        account_status: RobloxPaidAccessFiatPaidAccessServiceV1FiatPayoutAccountStatus | Unset
        if isinstance(_account_status, Unset):
            account_status = UNSET
        else:
            account_status = RobloxPaidAccessFiatPaidAccessServiceV1FiatPayoutAccountStatus(_account_status)

        roblox_paid_access_fiat_paid_access_service_v1_get_fiat_payout_account_status_response = cls(
            account_status=account_status,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_get_fiat_payout_account_status_response
