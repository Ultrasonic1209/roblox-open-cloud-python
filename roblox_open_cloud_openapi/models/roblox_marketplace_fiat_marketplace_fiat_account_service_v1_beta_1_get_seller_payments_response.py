from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_page_response_info import (
        RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo,
    )
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_seller_payment import (
        RobloxMarketplaceFiatSharedV1Beta1SellerPayment,
    )


T = TypeVar("T", bound="RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerPaymentsResponse")


@_attrs_define
class RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerPaymentsResponse:
    """
    Attributes:
        seller_payments (list[RobloxMarketplaceFiatSharedV1Beta1SellerPayment] | None | Unset):
        page_info (RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset):
    """

    seller_payments: list[RobloxMarketplaceFiatSharedV1Beta1SellerPayment] | None | Unset = UNSET
    page_info: RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        seller_payments: list[dict[str, Any]] | None | Unset
        if isinstance(self.seller_payments, Unset):
            seller_payments = UNSET
        elif isinstance(self.seller_payments, list):
            seller_payments = []
            for seller_payments_type_0_item_data in self.seller_payments:
                seller_payments_type_0_item = seller_payments_type_0_item_data.to_dict()
                seller_payments.append(seller_payments_type_0_item)

        else:
            seller_payments = self.seller_payments

        page_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.page_info, Unset):
            page_info = self.page_info.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if seller_payments is not UNSET:
            field_dict["sellerPayments"] = seller_payments
        if page_info is not UNSET:
            field_dict["pageInfo"] = page_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_page_response_info import (
            RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo,  # noqa: PLC0415
        )
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_seller_payment import (
            RobloxMarketplaceFiatSharedV1Beta1SellerPayment,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_seller_payments(
            data: object,
        ) -> list[RobloxMarketplaceFiatSharedV1Beta1SellerPayment] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                seller_payments_type_0 = []
                _seller_payments_type_0 = data
                for seller_payments_type_0_item_data in _seller_payments_type_0:
                    seller_payments_type_0_item = RobloxMarketplaceFiatSharedV1Beta1SellerPayment.from_dict(
                        seller_payments_type_0_item_data
                    )

                    seller_payments_type_0.append(seller_payments_type_0_item)

                return seller_payments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RobloxMarketplaceFiatSharedV1Beta1SellerPayment] | None | Unset, data)

        seller_payments = _parse_seller_payments(d.pop("sellerPayments", UNSET))

        _page_info = d.pop("pageInfo", UNSET)
        page_info: RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset
        if isinstance(_page_info, Unset):
            page_info = UNSET
        else:
            page_info = RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo.from_dict(_page_info)

        roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_payments_response = cls(
            seller_payments=seller_payments,
            page_info=page_info,
        )

        return roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_payments_response
