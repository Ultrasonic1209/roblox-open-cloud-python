from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_developer_subscription_pricing_response_price_tier_prices_type_0 import (
        GetDeveloperSubscriptionPricingResponsePriceTierPricesType0,
    )
    from ..models.get_developer_subscription_pricing_response_rev_share_stat_models_type_0 import (
        GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0,
    )


T = TypeVar("T", bound="GetDeveloperSubscriptionPricingResponse")


@_attrs_define
class GetDeveloperSubscriptionPricingResponse:
    """GetDeveloperSubscriptionPricingResponse.

    Attributes:
        price_tier_prices (GetDeveloperSubscriptionPricingResponsePriceTierPricesType0 | None | Unset): The mapping of
            price (in USD) to each price tier.
        rev_share_stat_models (GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0 | None | Unset): The
            mapping of price to RevShare stat by platform.
    """

    price_tier_prices: GetDeveloperSubscriptionPricingResponsePriceTierPricesType0 | None | Unset = UNSET
    rev_share_stat_models: GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0 | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_developer_subscription_pricing_response_price_tier_prices_type_0 import (
            GetDeveloperSubscriptionPricingResponsePriceTierPricesType0,  # noqa: PLC0415
        )
        from ..models.get_developer_subscription_pricing_response_rev_share_stat_models_type_0 import (
            GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0,  # noqa: PLC0415
        )

        price_tier_prices: dict[str, Any] | None | Unset
        if isinstance(self.price_tier_prices, Unset):
            price_tier_prices = UNSET
        elif isinstance(self.price_tier_prices, GetDeveloperSubscriptionPricingResponsePriceTierPricesType0):
            price_tier_prices = self.price_tier_prices.to_dict()
        else:
            price_tier_prices = self.price_tier_prices

        rev_share_stat_models: dict[str, Any] | None | Unset
        if isinstance(self.rev_share_stat_models, Unset):
            rev_share_stat_models = UNSET
        elif isinstance(self.rev_share_stat_models, GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0):
            rev_share_stat_models = self.rev_share_stat_models.to_dict()
        else:
            rev_share_stat_models = self.rev_share_stat_models

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if price_tier_prices is not UNSET:
            field_dict["priceTierPrices"] = price_tier_prices
        if rev_share_stat_models is not UNSET:
            field_dict["revShareStatModels"] = rev_share_stat_models

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_developer_subscription_pricing_response_price_tier_prices_type_0 import (
            GetDeveloperSubscriptionPricingResponsePriceTierPricesType0,  # noqa: PLC0415
        )
        from ..models.get_developer_subscription_pricing_response_rev_share_stat_models_type_0 import (
            GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_price_tier_prices(
            data: object,
        ) -> GetDeveloperSubscriptionPricingResponsePriceTierPricesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_tier_prices_type_0 = GetDeveloperSubscriptionPricingResponsePriceTierPricesType0.from_dict(data)

                return price_tier_prices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetDeveloperSubscriptionPricingResponsePriceTierPricesType0 | None | Unset, data)

        price_tier_prices = _parse_price_tier_prices(d.pop("priceTierPrices", UNSET))

        def _parse_rev_share_stat_models(
            data: object,
        ) -> GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rev_share_stat_models_type_0 = GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0.from_dict(
                    data
                )

                return rev_share_stat_models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetDeveloperSubscriptionPricingResponseRevShareStatModelsType0 | None | Unset, data)

        rev_share_stat_models = _parse_rev_share_stat_models(d.pop("revShareStatModels", UNSET))

        get_developer_subscription_pricing_response = cls(
            price_tier_prices=price_tier_prices,
            rev_share_stat_models=rev_share_stat_models,
        )

        return get_developer_subscription_pricing_response
