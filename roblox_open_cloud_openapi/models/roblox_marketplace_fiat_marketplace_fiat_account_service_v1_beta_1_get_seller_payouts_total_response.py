from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money


T = TypeVar("T", bound="RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerPayoutsTotalResponse")


@_attrs_define
class RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerPayoutsTotalResponse:
    """
    Attributes:
        total_payout_amount (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
        total_pending_payout_amount (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
    """

    total_payout_amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET
    total_pending_payout_amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        total_payout_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_payout_amount, Unset):
            total_payout_amount = self.total_payout_amount.to_dict()

        total_pending_payout_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_pending_payout_amount, Unset):
            total_pending_payout_amount = self.total_pending_payout_amount.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if total_payout_amount is not UNSET:
            field_dict["totalPayoutAmount"] = total_payout_amount
        if total_pending_payout_amount is not UNSET:
            field_dict["totalPendingPayoutAmount"] = total_pending_payout_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money  # noqa: PLC0415

        d = dict(src_dict)
        _total_payout_amount = d.pop("totalPayoutAmount", UNSET)
        total_payout_amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_total_payout_amount, Unset):
            total_payout_amount = UNSET
        else:
            total_payout_amount = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(_total_payout_amount)

        _total_pending_payout_amount = d.pop("totalPendingPayoutAmount", UNSET)
        total_pending_payout_amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_total_pending_payout_amount, Unset):
            total_pending_payout_amount = UNSET
        else:
            total_pending_payout_amount = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(
                _total_pending_payout_amount
            )

        roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_payouts_total_response = cls(
            total_payout_amount=total_payout_amount,
            total_pending_payout_amount=total_pending_payout_amount,
        )

        return roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_payouts_total_response
