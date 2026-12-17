from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo:
    """
    Attributes:
        next_cursor (None | str | Unset):
        has_more (bool | Unset):
        previous_cursor (None | str | Unset):
    """

    next_cursor: None | str | Unset = UNSET
    has_more: bool | Unset = UNSET
    previous_cursor: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        has_more = self.has_more

        previous_cursor: None | str | Unset
        if isinstance(self.previous_cursor, Unset):
            previous_cursor = UNSET
        else:
            previous_cursor = self.previous_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if has_more is not UNSET:
            field_dict["hasMore"] = has_more
        if previous_cursor is not UNSET:
            field_dict["previousCursor"] = previous_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

        has_more = d.pop("hasMore", UNSET)

        def _parse_previous_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_cursor = _parse_previous_cursor(d.pop("previousCursor", UNSET))

        roblox_marketplace_fiat_shared_v1_beta_1_page_response_info = cls(
            next_cursor=next_cursor,
            has_more=has_more,
            previous_cursor=previous_cursor,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_page_response_info
