from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.gifting_trading_status import GiftingTradingStatus

T = TypeVar("T", bound="GetGiftingTradingStatusResponse")


@_attrs_define
class GetGiftingTradingStatusResponse:
    """Response for GetGiftingTradingStatus operation

    Attributes:
        gifting_trading_status (GiftingTradingStatus): Enum representing the gifting/trading status of a universe.
            Used to populate gifting/trading acknowledgement modal on creator hub developer products page.
    """

    gifting_trading_status: GiftingTradingStatus

    def to_dict(self) -> dict[str, Any]:
        gifting_trading_status = self.gifting_trading_status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "giftingTradingStatus": gifting_trading_status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gifting_trading_status = GiftingTradingStatus(d.pop("giftingTradingStatus"))

        get_gifting_trading_status_response = cls(
            gifting_trading_status=gifting_trading_status,
        )

        return get_gifting_trading_status_response
