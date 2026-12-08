from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxBadgesApiBadgesOrderingBin")


@_attrs_define
class RobloxBadgesApiBadgesOrderingBin:
    """An ordering bin that contains the new upper and lower bounds, as badge ids, to move a set of badge ids between.

    Attributes:
        upper_bound (int | Unset): The badge id of the badge whose rank will be used as the upper bound for re-ordering
        ids (list[int] | Unset): An list of badge ids in the order in which they should appear between the upper and
            lower bounds
        lower_bound (int | Unset): The badge id of the badge whose rank will be used as the lower bound for re-ordering
    """

    upper_bound: int | Unset = UNSET
    ids: list[int] | Unset = UNSET
    lower_bound: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        upper_bound = self.upper_bound

        ids: list[int] | Unset = UNSET
        if not isinstance(self.ids, Unset):
            ids = self.ids

        lower_bound = self.lower_bound

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if upper_bound is not UNSET:
            field_dict["UpperBound"] = upper_bound
        if ids is not UNSET:
            field_dict["Ids"] = ids
        if lower_bound is not UNSET:
            field_dict["LowerBound"] = lower_bound

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        upper_bound = d.pop("UpperBound", UNSET)

        ids = cast(list[int], d.pop("Ids", UNSET))

        lower_bound = d.pop("LowerBound", UNSET)

        roblox_badges_api_badges_ordering_bin = cls(
            upper_bound=upper_bound,
            ids=ids,
            lower_bound=lower_bound,
        )

        return roblox_badges_api_badges_ordering_bin
