from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_badges_api_badges_ordering_bin import RobloxBadgesApiBadgesOrderingBin


T = TypeVar("T", bound="RobloxBadgesApiUpdateBadgesOrderRequest")


@_attrs_define
class RobloxBadgesApiUpdateBadgesOrderRequest:
    """A request model used for updating badge information.

    Attributes:
        ordering_bins (list[RobloxBadgesApiBadgesOrderingBin] | Unset): The table that contains definitions for
            reordering badges
    """

    ordering_bins: list[RobloxBadgesApiBadgesOrderingBin] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ordering_bins: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.ordering_bins, Unset):
            ordering_bins = []
            for ordering_bins_item_data in self.ordering_bins:
                ordering_bins_item = ordering_bins_item_data.to_dict()
                ordering_bins.append(ordering_bins_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ordering_bins is not UNSET:
            field_dict["orderingBins"] = ordering_bins

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_badges_api_badges_ordering_bin import RobloxBadgesApiBadgesOrderingBin  # noqa: PLC0415

        d = dict(src_dict)
        _ordering_bins = d.pop("orderingBins", UNSET)
        ordering_bins: list[RobloxBadgesApiBadgesOrderingBin] | Unset = UNSET
        if _ordering_bins is not UNSET:
            ordering_bins = []
            for ordering_bins_item_data in _ordering_bins:
                ordering_bins_item = RobloxBadgesApiBadgesOrderingBin.from_dict(ordering_bins_item_data)

                ordering_bins.append(ordering_bins_item)

        roblox_badges_api_update_badges_order_request = cls(
            ordering_bins=ordering_bins,
        )

        return roblox_badges_api_update_badges_order_request
