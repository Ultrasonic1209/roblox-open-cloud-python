from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_page_response_info import (
        RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo,
    )
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_payout import RobloxMarketplaceFiatSharedV1Beta1Payout


T = TypeVar("T", bound="RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerPayoutsResponse")


@_attrs_define
class RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerPayoutsResponse:
    """
    Attributes:
        payouts (list[RobloxMarketplaceFiatSharedV1Beta1Payout] | None | Unset):
        page_info (RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset):
    """

    payouts: list[RobloxMarketplaceFiatSharedV1Beta1Payout] | None | Unset = UNSET
    page_info: RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        payouts: list[dict[str, Any]] | None | Unset
        if isinstance(self.payouts, Unset):
            payouts = UNSET
        elif isinstance(self.payouts, list):
            payouts = []
            for payouts_type_0_item_data in self.payouts:
                payouts_type_0_item = payouts_type_0_item_data.to_dict()
                payouts.append(payouts_type_0_item)

        else:
            payouts = self.payouts

        page_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.page_info, Unset):
            page_info = self.page_info.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if payouts is not UNSET:
            field_dict["payouts"] = payouts
        if page_info is not UNSET:
            field_dict["pageInfo"] = page_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_page_response_info import (
            RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo,  # noqa: PLC0415
        )
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_payout import RobloxMarketplaceFiatSharedV1Beta1Payout  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_payouts(data: object) -> list[RobloxMarketplaceFiatSharedV1Beta1Payout] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                payouts_type_0 = []
                _payouts_type_0 = data
                for payouts_type_0_item_data in _payouts_type_0:
                    payouts_type_0_item = RobloxMarketplaceFiatSharedV1Beta1Payout.from_dict(payouts_type_0_item_data)

                    payouts_type_0.append(payouts_type_0_item)

                return payouts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RobloxMarketplaceFiatSharedV1Beta1Payout] | None | Unset, data)

        payouts = _parse_payouts(d.pop("payouts", UNSET))

        _page_info = d.pop("pageInfo", UNSET)
        page_info: RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset
        if isinstance(_page_info, Unset):
            page_info = UNSET
        else:
            page_info = RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo.from_dict(_page_info)

        roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_payouts_response = cls(
            payouts=payouts,
            page_info=page_info,
        )

        return roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_payouts_response
