from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_base_payment import (
        RobloxMarketplaceFiatSharedV1Beta1BasePayment,
    )
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_seller import RobloxMarketplaceFiatSharedV1Beta1Seller


T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1PurchaserPayment:
    """
    Attributes:
        base_payment (RobloxMarketplaceFiatSharedV1Beta1BasePayment | Unset):
        seller (RobloxMarketplaceFiatSharedV1Beta1Seller | Unset):
        seller_name (None | str | Unset):
    """

    base_payment: RobloxMarketplaceFiatSharedV1Beta1BasePayment | Unset = UNSET
    seller: RobloxMarketplaceFiatSharedV1Beta1Seller | Unset = UNSET
    seller_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        base_payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_payment, Unset):
            base_payment = self.base_payment.to_dict()

        seller: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seller, Unset):
            seller = self.seller.to_dict()

        seller_name: None | str | Unset
        if isinstance(self.seller_name, Unset):
            seller_name = UNSET
        else:
            seller_name = self.seller_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if base_payment is not UNSET:
            field_dict["basePayment"] = base_payment
        if seller is not UNSET:
            field_dict["seller"] = seller
        if seller_name is not UNSET:
            field_dict["sellerName"] = seller_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_base_payment import (
            RobloxMarketplaceFiatSharedV1Beta1BasePayment,  # noqa: PLC0415
        )
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_seller import RobloxMarketplaceFiatSharedV1Beta1Seller  # noqa: PLC0415

        d = dict(src_dict)
        _base_payment = d.pop("basePayment", UNSET)
        base_payment: RobloxMarketplaceFiatSharedV1Beta1BasePayment | Unset
        if isinstance(_base_payment, Unset):
            base_payment = UNSET
        else:
            base_payment = RobloxMarketplaceFiatSharedV1Beta1BasePayment.from_dict(_base_payment)

        _seller = d.pop("seller", UNSET)
        seller: RobloxMarketplaceFiatSharedV1Beta1Seller | Unset
        if isinstance(_seller, Unset):
            seller = UNSET
        else:
            seller = RobloxMarketplaceFiatSharedV1Beta1Seller.from_dict(_seller)

        def _parse_seller_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seller_name = _parse_seller_name(d.pop("sellerName", UNSET))

        roblox_marketplace_fiat_shared_v1_beta_1_purchaser_payment = cls(
            base_payment=base_payment,
            seller=seller,
            seller_name=seller_name,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_purchaser_payment
