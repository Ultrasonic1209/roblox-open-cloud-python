from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PriceChangeCountBreakdown")


@_attrs_define
class PriceChangeCountBreakdown:
    """Aggregate counts of products in an experiment bucketed by the direction of the recommended price change.

    Attributes:
        increased (int): Number of products whose new price is higher than the original.
        decreased (int): Number of products whose new price is lower than the original.
        no_change (int): Number of products whose price is unchanged from the original.
    """

    increased: int
    decreased: int
    no_change: int

    def to_dict(self) -> dict[str, Any]:
        increased = self.increased

        decreased = self.decreased

        no_change = self.no_change

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "increased": increased,
                "decreased": decreased,
                "noChange": no_change,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        increased = d.pop("increased")

        decreased = d.pop("decreased")

        no_change = d.pop("noChange")

        price_change_count_breakdown = cls(
            increased=increased,
            decreased=decreased,
            no_change=no_change,
        )

        return price_change_count_breakdown
