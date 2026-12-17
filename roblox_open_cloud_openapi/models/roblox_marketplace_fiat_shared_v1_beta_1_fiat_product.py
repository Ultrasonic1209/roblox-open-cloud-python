from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_marketplacepublishing_marketplacepublishingrequirementsservice_v1_beta_1_restriction import (
    RobloxMarketplacepublishingMarketplacepublishingrequirementsserviceV1Beta1Restriction,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_fiat_product_key import (
        RobloxMarketplaceFiatSharedV1Beta1FiatProductKey,
    )
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_seller import RobloxMarketplaceFiatSharedV1Beta1Seller


T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1FiatProduct")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1FiatProduct:
    """
    Attributes:
        product_key (RobloxMarketplaceFiatSharedV1Beta1FiatProductKey | Unset):
        price (RobloxMarketplaceFiatSharedV1Beta1Money | Unset):
        purchasable_per_seller (bool | Unset):
        restrictions (list[RobloxMarketplacepublishingMarketplacepublishingrequirementsserviceV1Beta1Restriction] | None
            | Unset):
        purchasable (bool | Unset):
        seller (RobloxMarketplaceFiatSharedV1Beta1Seller | Unset):
        is_free (bool | Unset):
    """

    product_key: RobloxMarketplaceFiatSharedV1Beta1FiatProductKey | Unset = UNSET
    price: RobloxMarketplaceFiatSharedV1Beta1Money | Unset = UNSET
    purchasable_per_seller: bool | Unset = UNSET
    restrictions: (
        list[RobloxMarketplacepublishingMarketplacepublishingrequirementsserviceV1Beta1Restriction] | None | Unset
    ) = UNSET
    purchasable: bool | Unset = UNSET
    seller: RobloxMarketplaceFiatSharedV1Beta1Seller | Unset = UNSET
    is_free: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        product_key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.product_key, Unset):
            product_key = self.product_key.to_dict()

        price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price, Unset):
            price = self.price.to_dict()

        purchasable_per_seller = self.purchasable_per_seller

        restrictions: list[str] | None | Unset
        if isinstance(self.restrictions, Unset):
            restrictions = UNSET
        elif isinstance(self.restrictions, list):
            restrictions = []
            for restrictions_type_0_item_data in self.restrictions:
                restrictions_type_0_item = restrictions_type_0_item_data.value
                restrictions.append(restrictions_type_0_item)

        else:
            restrictions = self.restrictions

        purchasable = self.purchasable

        seller: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seller, Unset):
            seller = self.seller.to_dict()

        is_free = self.is_free

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if product_key is not UNSET:
            field_dict["productKey"] = product_key
        if price is not UNSET:
            field_dict["price"] = price
        if purchasable_per_seller is not UNSET:
            field_dict["purchasablePerSeller"] = purchasable_per_seller
        if restrictions is not UNSET:
            field_dict["restrictions"] = restrictions
        if purchasable is not UNSET:
            field_dict["purchasable"] = purchasable
        if seller is not UNSET:
            field_dict["seller"] = seller
        if is_free is not UNSET:
            field_dict["isFree"] = is_free

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_fiat_product_key import (
            RobloxMarketplaceFiatSharedV1Beta1FiatProductKey,  # noqa: PLC0415
        )
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_money import RobloxMarketplaceFiatSharedV1Beta1Money  # noqa: PLC0415
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_seller import RobloxMarketplaceFiatSharedV1Beta1Seller  # noqa: PLC0415

        d = dict(src_dict)
        _product_key = d.pop("productKey", UNSET)
        product_key: RobloxMarketplaceFiatSharedV1Beta1FiatProductKey | Unset
        if isinstance(_product_key, Unset):
            product_key = UNSET
        else:
            product_key = RobloxMarketplaceFiatSharedV1Beta1FiatProductKey.from_dict(_product_key)

        _price = d.pop("price", UNSET)
        price: RobloxMarketplaceFiatSharedV1Beta1Money | Unset
        if isinstance(_price, Unset):
            price = UNSET
        else:
            price = RobloxMarketplaceFiatSharedV1Beta1Money.from_dict(_price)

        purchasable_per_seller = d.pop("purchasablePerSeller", UNSET)

        def _parse_restrictions(
            data: object,
        ) -> list[RobloxMarketplacepublishingMarketplacepublishingrequirementsserviceV1Beta1Restriction] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                restrictions_type_0 = []
                _restrictions_type_0 = data
                for restrictions_type_0_item_data in _restrictions_type_0:
                    restrictions_type_0_item = (
                        RobloxMarketplacepublishingMarketplacepublishingrequirementsserviceV1Beta1Restriction(
                            restrictions_type_0_item_data
                        )
                    )

                    restrictions_type_0.append(restrictions_type_0_item)

                return restrictions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                list[RobloxMarketplacepublishingMarketplacepublishingrequirementsserviceV1Beta1Restriction]
                | None
                | Unset,
                data,
            )

        restrictions = _parse_restrictions(d.pop("restrictions", UNSET))

        purchasable = d.pop("purchasable", UNSET)

        _seller = d.pop("seller", UNSET)
        seller: RobloxMarketplaceFiatSharedV1Beta1Seller | Unset
        if isinstance(_seller, Unset):
            seller = UNSET
        else:
            seller = RobloxMarketplaceFiatSharedV1Beta1Seller.from_dict(_seller)

        is_free = d.pop("isFree", UNSET)

        roblox_marketplace_fiat_shared_v1_beta_1_fiat_product = cls(
            product_key=product_key,
            price=price,
            purchasable_per_seller=purchasable_per_seller,
            restrictions=restrictions,
            purchasable=purchasable,
            seller=seller,
            is_free=is_free,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_fiat_product
