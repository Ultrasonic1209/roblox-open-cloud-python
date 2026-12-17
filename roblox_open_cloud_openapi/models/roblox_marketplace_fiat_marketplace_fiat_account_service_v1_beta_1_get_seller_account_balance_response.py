from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money


T = TypeVar("T", bound="RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse")


@_attrs_define
class RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse:
    """
    Attributes:
        total_balance (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
        available_balance (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
        pending_balance (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
    """

    total_balance: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET
    available_balance: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET
    pending_balance: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        total_balance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_balance, Unset):
            total_balance = self.total_balance.to_dict()

        available_balance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.available_balance, Unset):
            available_balance = self.available_balance.to_dict()

        pending_balance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pending_balance, Unset):
            pending_balance = self.pending_balance.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if total_balance is not UNSET:
            field_dict["totalBalance"] = total_balance
        if available_balance is not UNSET:
            field_dict["availableBalance"] = available_balance
        if pending_balance is not UNSET:
            field_dict["pendingBalance"] = pending_balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money  # noqa: PLC0415

        d = dict(src_dict)
        _total_balance = d.pop("totalBalance", UNSET)
        total_balance: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_total_balance, Unset):
            total_balance = UNSET
        else:
            total_balance = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(_total_balance)

        _available_balance = d.pop("availableBalance", UNSET)
        available_balance: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_available_balance, Unset):
            available_balance = UNSET
        else:
            available_balance = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(_available_balance)

        _pending_balance = d.pop("pendingBalance", UNSET)
        pending_balance: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_pending_balance, Unset):
            pending_balance = UNSET
        else:
            pending_balance = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(_pending_balance)

        roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_account_balance_response = cls(
            total_balance=total_balance,
            available_balance=available_balance,
            pending_balance=pending_balance,
        )

        return roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_account_balance_response
