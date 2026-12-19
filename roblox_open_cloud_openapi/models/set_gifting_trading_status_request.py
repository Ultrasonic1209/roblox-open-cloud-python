from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetGiftingTradingStatusRequest")


@_attrs_define
class SetGiftingTradingStatusRequest:
    """Request to set the gifting/trading status of a universe.

    Attributes:
        has_gifting_trading (bool): Whether the universe has gifting/trading features.
    """

    has_gifting_trading: bool

    def to_dict(self) -> dict[str, Any]:
        has_gifting_trading = self.has_gifting_trading

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hasGiftingTrading": has_gifting_trading,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        has_gifting_trading = d.pop("hasGiftingTrading")

        set_gifting_trading_status_request = cls(
            has_gifting_trading=has_gifting_trading,
        )

        return set_gifting_trading_status_request
