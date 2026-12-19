from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_purchase_details import (
        RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails,
    )


T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse:
    """
    Attributes:
        purchases (list[RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails] | None | Unset):
        next_cursor (None | str | Unset):
        previous_cursor (None | str | Unset):
        has_more (bool | Unset):
    """

    purchases: list[RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails] | None | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    previous_cursor: None | str | Unset = UNSET
    has_more: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        purchases: list[dict[str, Any]] | None | Unset
        if isinstance(self.purchases, Unset):
            purchases = UNSET
        elif isinstance(self.purchases, list):
            purchases = []
            for purchases_type_0_item_data in self.purchases:
                purchases_type_0_item = purchases_type_0_item_data.to_dict()
                purchases.append(purchases_type_0_item)

        else:
            purchases = self.purchases

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        previous_cursor: None | str | Unset
        if isinstance(self.previous_cursor, Unset):
            previous_cursor = UNSET
        else:
            previous_cursor = self.previous_cursor

        has_more = self.has_more

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if purchases is not UNSET:
            field_dict["purchases"] = purchases
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if previous_cursor is not UNSET:
            field_dict["previousCursor"] = previous_cursor
        if has_more is not UNSET:
            field_dict["hasMore"] = has_more

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_purchase_details import (
            RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_purchases(
            data: object,
        ) -> list[RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                purchases_type_0 = []
                _purchases_type_0 = data
                for purchases_type_0_item_data in _purchases_type_0:
                    purchases_type_0_item = RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails.from_dict(
                        purchases_type_0_item_data
                    )

                    purchases_type_0.append(purchases_type_0_item)

                return purchases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails] | None | Unset, data)

        purchases = _parse_purchases(d.pop("purchases", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

        def _parse_previous_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_cursor = _parse_previous_cursor(d.pop("previousCursor", UNSET))

        has_more = d.pop("hasMore", UNSET)

        roblox_paid_access_fiat_paid_access_service_v1_get_purchases_by_product_response = cls(
            purchases=purchases,
            next_cursor=next_cursor,
            previous_cursor=previous_cursor,
            has_more=has_more,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_get_purchases_by_product_response
