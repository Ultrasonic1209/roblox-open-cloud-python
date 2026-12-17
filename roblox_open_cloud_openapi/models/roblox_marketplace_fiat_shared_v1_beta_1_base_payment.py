from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_marketplace_fiat_shared_v1_beta_1_purchase_charge_status import (
    RobloxMarketplaceFiatSharedV1Beta1PurchaseChargeStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_fiat_product_key import (
        RobloxMarketplaceFiatSharedV1Beta1FiatProductKey,
    )
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money


T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1BasePayment")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1BasePayment:
    """
    Attributes:
        product_key (RobloxMarketplaceFiatSharedV1Beta1FiatProductKey | Unset):
        product_name (None | str | Unset):
        total_amount (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
        payment_date_time (datetime.datetime | None | Unset):
        purchase_charge_status (RobloxMarketplaceFiatSharedV1Beta1PurchaseChargeStatus | Unset):
    """

    product_key: RobloxMarketplaceFiatSharedV1Beta1FiatProductKey | Unset = UNSET
    product_name: None | str | Unset = UNSET
    total_amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET
    payment_date_time: datetime.datetime | None | Unset = UNSET
    purchase_charge_status: RobloxMarketplaceFiatSharedV1Beta1PurchaseChargeStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        product_key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_key, Unset):
            product_key = self.product_key.to_dict()

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        total_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_amount, Unset):
            total_amount = self.total_amount.to_dict()

        payment_date_time: None | str | Unset
        if isinstance(self.payment_date_time, Unset):
            payment_date_time = UNSET
        elif isinstance(self.payment_date_time, datetime.datetime):
            payment_date_time = self.payment_date_time.isoformat()
        else:
            payment_date_time = self.payment_date_time

        purchase_charge_status: str | Unset = UNSET
        if not isinstance(self.purchase_charge_status, Unset):
            purchase_charge_status = self.purchase_charge_status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if product_key is not UNSET:
            field_dict["productKey"] = product_key
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if payment_date_time is not UNSET:
            field_dict["paymentDateTime"] = payment_date_time
        if purchase_charge_status is not UNSET:
            field_dict["purchaseChargeStatus"] = purchase_charge_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_fiat_product_key import (
            RobloxMarketplaceFiatSharedV1Beta1FiatProductKey,  # noqa: PLC0415
        )
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money  # noqa: PLC0415

        d = dict(src_dict)
        _product_key = d.pop("productKey", UNSET)
        product_key: RobloxMarketplaceFiatSharedV1Beta1FiatProductKey | Unset
        if isinstance(_product_key, Unset):
            product_key = UNSET
        else:
            product_key = RobloxMarketplaceFiatSharedV1Beta1FiatProductKey.from_dict(_product_key)

        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))

        _total_amount = d.pop("totalAmount", UNSET)
        total_amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_total_amount, Unset):
            total_amount = UNSET
        else:
            total_amount = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(_total_amount)

        def _parse_payment_date_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_date_time_type_0 = datetime.datetime.fromisoformat(data)

                return payment_date_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        payment_date_time = _parse_payment_date_time(d.pop("paymentDateTime", UNSET))

        _purchase_charge_status = d.pop("purchaseChargeStatus", UNSET)
        purchase_charge_status: RobloxMarketplaceFiatSharedV1Beta1PurchaseChargeStatus | Unset
        if isinstance(_purchase_charge_status, Unset):
            purchase_charge_status = UNSET
        else:
            purchase_charge_status = RobloxMarketplaceFiatSharedV1Beta1PurchaseChargeStatus(_purchase_charge_status)

        roblox_marketplace_fiat_shared_v1_beta_1_base_payment = cls(
            product_key=product_key,
            product_name=product_name,
            total_amount=total_amount,
            payment_date_time=payment_date_time,
            purchase_charge_status=purchase_charge_status,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_base_payment
