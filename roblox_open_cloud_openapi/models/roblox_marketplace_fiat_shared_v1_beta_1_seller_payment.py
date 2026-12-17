from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_base_payment import (
        RobloxMarketplaceFiatSharedV1Beta1BasePayment,
    )
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_purchaser import RobloxMarketplaceFiatSharedV1Beta1Purchaser


T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1SellerPayment")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1SellerPayment:
    """
    Attributes:
        base_payment (RobloxMarketplaceFiatSharedV1Beta1BasePayment | Unset):
        purchaser (RobloxMarketplaceFiatSharedV1Beta1Purchaser | Unset):
        purchaser_name (None | str | Unset):
        net_amount (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
    """

    base_payment: RobloxMarketplaceFiatSharedV1Beta1BasePayment | Unset = UNSET
    purchaser: RobloxMarketplaceFiatSharedV1Beta1Purchaser | Unset = UNSET
    purchaser_name: None | str | Unset = UNSET
    net_amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        base_payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_payment, Unset):
            base_payment = self.base_payment.to_dict()

        purchaser: dict[str, Any] | Unset = UNSET
        if not isinstance(self.purchaser, Unset):
            purchaser = self.purchaser.to_dict()

        purchaser_name: None | str | Unset
        if isinstance(self.purchaser_name, Unset):
            purchaser_name = UNSET
        else:
            purchaser_name = self.purchaser_name

        net_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net_amount, Unset):
            net_amount = self.net_amount.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if base_payment is not UNSET:
            field_dict["basePayment"] = base_payment
        if purchaser is not UNSET:
            field_dict["purchaser"] = purchaser
        if purchaser_name is not UNSET:
            field_dict["purchaserName"] = purchaser_name
        if net_amount is not UNSET:
            field_dict["netAmount"] = net_amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_base_payment import (
            RobloxMarketplaceFiatSharedV1Beta1BasePayment,  # noqa: PLC0415
        )
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money  # noqa: PLC0415
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_purchaser import (
            RobloxMarketplaceFiatSharedV1Beta1Purchaser,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _base_payment = d.pop("basePayment", UNSET)
        base_payment: RobloxMarketplaceFiatSharedV1Beta1BasePayment | Unset
        if isinstance(_base_payment, Unset):
            base_payment = UNSET
        else:
            base_payment = RobloxMarketplaceFiatSharedV1Beta1BasePayment.from_dict(_base_payment)

        _purchaser = d.pop("purchaser", UNSET)
        purchaser: RobloxMarketplaceFiatSharedV1Beta1Purchaser | Unset
        if isinstance(_purchaser, Unset):
            purchaser = UNSET
        else:
            purchaser = RobloxMarketplaceFiatSharedV1Beta1Purchaser.from_dict(_purchaser)

        def _parse_purchaser_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchaser_name = _parse_purchaser_name(d.pop("purchaserName", UNSET))

        _net_amount = d.pop("netAmount", UNSET)
        net_amount: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_net_amount, Unset):
            net_amount = UNSET
        else:
            net_amount = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(_net_amount)

        roblox_marketplace_fiat_shared_v1_beta_1_seller_payment = cls(
            base_payment=base_payment,
            purchaser=purchaser,
            purchaser_name=purchaser_name,
            net_amount=net_amount,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_seller_payment
