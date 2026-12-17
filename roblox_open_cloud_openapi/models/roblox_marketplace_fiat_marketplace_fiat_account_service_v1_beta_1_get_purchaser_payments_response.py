from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_page_response_info import (
        RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo,
    )
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_purchaser_payment import (
        RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment,
    )


T = TypeVar("T", bound="RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse")


@_attrs_define
class RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse:
    """
    Attributes:
        purchaser_payments (list[RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment] | None | Unset):
        page_info (RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset):
    """

    purchaser_payments: list[RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment] | None | Unset = UNSET
    page_info: RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        purchaser_payments: list[dict[str, Any]] | None | Unset
        if isinstance(self.purchaser_payments, Unset):
            purchaser_payments = UNSET
        elif isinstance(self.purchaser_payments, list):
            purchaser_payments = []
            for purchaser_payments_type_0_item_data in self.purchaser_payments:
                purchaser_payments_type_0_item = purchaser_payments_type_0_item_data.to_dict()
                purchaser_payments.append(purchaser_payments_type_0_item)

        else:
            purchaser_payments = self.purchaser_payments

        page_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.page_info, Unset):
            page_info = self.page_info.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if purchaser_payments is not UNSET:
            field_dict["purchaserPayments"] = purchaser_payments
        if page_info is not UNSET:
            field_dict["pageInfo"] = page_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_page_response_info import (
            RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo,  # noqa: PLC0415
        )
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_purchaser_payment import (
            RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_purchaser_payments(
            data: object,
        ) -> list[RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                purchaser_payments_type_0 = []
                _purchaser_payments_type_0 = data
                for purchaser_payments_type_0_item_data in _purchaser_payments_type_0:
                    purchaser_payments_type_0_item = RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment.from_dict(
                        purchaser_payments_type_0_item_data
                    )

                    purchaser_payments_type_0.append(purchaser_payments_type_0_item)

                return purchaser_payments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment] | None | Unset, data)

        purchaser_payments = _parse_purchaser_payments(d.pop("purchaserPayments", UNSET))

        _page_info = d.pop("pageInfo", UNSET)
        page_info: RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset
        if isinstance(_page_info, Unset):
            page_info = UNSET
        else:
            page_info = RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo.from_dict(_page_info)

        roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_purchaser_payments_response = cls(
            purchaser_payments=purchaser_payments,
            page_info=page_info,
        )

        return roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_purchaser_payments_response
