from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.developer_subscriptions_api_money import DeveloperSubscriptionsApiMoney


T = TypeVar("T", bound="PurchaseRevSharePayout")


@_attrs_define
class PurchaseRevSharePayout:
    """Purchase price in Robux payout by platform.

    Attributes:
        price_tier (DeveloperSubscriptionsApiMoney | None | Unset): Price tier.
        first_purchase_payout_in_robux (int | Unset): First subscription purchase payout in Robux.
        renewal_payout_amount_in_robux (int | Unset): Renewal subscription purchase payout in Robux.
    """

    price_tier: DeveloperSubscriptionsApiMoney | None | Unset = UNSET
    first_purchase_payout_in_robux: int | Unset = UNSET
    renewal_payout_amount_in_robux: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.developer_subscriptions_api_money import DeveloperSubscriptionsApiMoney  # noqa: PLC0415

        price_tier: dict[str, Any] | None | Unset
        if isinstance(self.price_tier, Unset):
            price_tier = UNSET
        elif isinstance(self.price_tier, DeveloperSubscriptionsApiMoney):
            price_tier = self.price_tier.to_dict()
        else:
            price_tier = self.price_tier

        first_purchase_payout_in_robux = self.first_purchase_payout_in_robux

        renewal_payout_amount_in_robux = self.renewal_payout_amount_in_robux

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if price_tier is not UNSET:
            field_dict["priceTier"] = price_tier
        if first_purchase_payout_in_robux is not UNSET:
            field_dict["firstPurchasePayoutInRobux"] = first_purchase_payout_in_robux
        if renewal_payout_amount_in_robux is not UNSET:
            field_dict["renewalPayoutAmountInRobux"] = renewal_payout_amount_in_robux

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_subscriptions_api_money import DeveloperSubscriptionsApiMoney  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_price_tier(data: object) -> DeveloperSubscriptionsApiMoney | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_tier_type_1 = DeveloperSubscriptionsApiMoney.from_dict(data)

                return price_tier_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeveloperSubscriptionsApiMoney | None | Unset, data)

        price_tier = _parse_price_tier(d.pop("priceTier", UNSET))

        first_purchase_payout_in_robux = d.pop("firstPurchasePayoutInRobux", UNSET)

        renewal_payout_amount_in_robux = d.pop("renewalPayoutAmountInRobux", UNSET)

        purchase_rev_share_payout = cls(
            price_tier=price_tier,
            first_purchase_payout_in_robux=first_purchase_payout_in_robux,
            renewal_payout_amount_in_robux=renewal_payout_amount_in_robux,
        )

        return purchase_rev_share_payout
