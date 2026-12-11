from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Discount")


@_attrs_define
class Discount:
    """
    Attributes:
        discount_campaign (None | str | Unset):
        robux_discount_percentage (float | None | Unset):
        robux_discount_amount (int | None | Unset):
        localized_discount_attribution (None | str | Unset):
    """

    discount_campaign: None | str | Unset = UNSET
    robux_discount_percentage: float | None | Unset = UNSET
    robux_discount_amount: int | None | Unset = UNSET
    localized_discount_attribution: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        discount_campaign: None | str | Unset
        if isinstance(self.discount_campaign, Unset):
            discount_campaign = UNSET
        else:
            discount_campaign = self.discount_campaign

        robux_discount_percentage: float | None | Unset
        if isinstance(self.robux_discount_percentage, Unset):
            robux_discount_percentage = UNSET
        else:
            robux_discount_percentage = self.robux_discount_percentage

        robux_discount_amount: int | None | Unset
        if isinstance(self.robux_discount_amount, Unset):
            robux_discount_amount = UNSET
        else:
            robux_discount_amount = self.robux_discount_amount

        localized_discount_attribution: None | str | Unset
        if isinstance(self.localized_discount_attribution, Unset):
            localized_discount_attribution = UNSET
        else:
            localized_discount_attribution = self.localized_discount_attribution

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if discount_campaign is not UNSET:
            field_dict["discountCampaign"] = discount_campaign
        if robux_discount_percentage is not UNSET:
            field_dict["robuxDiscountPercentage"] = robux_discount_percentage
        if robux_discount_amount is not UNSET:
            field_dict["robuxDiscountAmount"] = robux_discount_amount
        if localized_discount_attribution is not UNSET:
            field_dict["localizedDiscountAttribution"] = localized_discount_attribution

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_discount_campaign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_campaign = _parse_discount_campaign(d.pop("discountCampaign", UNSET))

        def _parse_robux_discount_percentage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        robux_discount_percentage = _parse_robux_discount_percentage(d.pop("robuxDiscountPercentage", UNSET))

        def _parse_robux_discount_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        robux_discount_amount = _parse_robux_discount_amount(d.pop("robuxDiscountAmount", UNSET))

        def _parse_localized_discount_attribution(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        localized_discount_attribution = _parse_localized_discount_attribution(
            d.pop("localizedDiscountAttribution", UNSET)
        )

        discount = cls(
            discount_campaign=discount_campaign,
            robux_discount_percentage=robux_discount_percentage,
            robux_discount_amount=robux_discount_amount,
            localized_discount_attribution=localized_discount_attribution,
        )

        return discount
