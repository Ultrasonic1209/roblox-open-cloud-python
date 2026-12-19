from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="MultiGetProfileInsightsRequest")


@_attrs_define
class MultiGetProfileInsightsRequest:
    """
    Attributes:
        user_ids (list[int] | None | Unset):
        count (int | Unset):
        ranking_strategy (None | str | Unset):
    """

    user_ids: list[int] | None | Unset = UNSET
    count: int | Unset = UNSET
    ranking_strategy: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user_ids: list[int] | None | Unset
        if isinstance(self.user_ids, Unset):
            user_ids = UNSET
        elif isinstance(self.user_ids, list):
            user_ids = self.user_ids

        else:
            user_ids = self.user_ids

        count = self.count

        ranking_strategy: None | str | Unset
        if isinstance(self.ranking_strategy, Unset):
            ranking_strategy = UNSET
        else:
            ranking_strategy = self.ranking_strategy

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if user_ids is not UNSET:
            field_dict["userIds"] = user_ids
        if count is not UNSET:
            field_dict["count"] = count
        if ranking_strategy is not UNSET:
            field_dict["rankingStrategy"] = ranking_strategy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_user_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                user_ids_type_0 = cast(list[int], data)

                return user_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        user_ids = _parse_user_ids(d.pop("userIds", UNSET))

        count = d.pop("count", UNSET)

        def _parse_ranking_strategy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ranking_strategy = _parse_ranking_strategy(d.pop("rankingStrategy", UNSET))

        multi_get_profile_insights_request = cls(
            user_ids=user_ids,
            count=count,
            ranking_strategy=ranking_strategy,
        )

        return multi_get_profile_insights_request
