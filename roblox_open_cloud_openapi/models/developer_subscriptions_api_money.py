from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeveloperSubscriptionsApiMoney")


@_attrs_define
class DeveloperSubscriptionsApiMoney:
    """
    Attributes:
        units (int | Unset):
        cents (int | Unset):
    """

    units: int | Unset = UNSET
    cents: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        units = self.units

        cents = self.cents

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if units is not UNSET:
            field_dict["units"] = units
        if cents is not UNSET:
            field_dict["cents"] = cents

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        units = d.pop("units", UNSET)

        cents = d.pop("cents", UNSET)

        developer_subscriptions_api_money = cls(
            units=units,
            cents=cents,
        )

        return developer_subscriptions_api_money
