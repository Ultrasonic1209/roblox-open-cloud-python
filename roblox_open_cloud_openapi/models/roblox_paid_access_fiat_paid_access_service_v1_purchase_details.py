from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_paid_access_fiat_paid_access_service_v1_purchase_status import (
    RobloxPaidAccessFiatPaidAccessServiceV1PurchaseStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_base_price import (
        RobloxPaidAccessFiatPaidAccessServiceV1BasePrice,
    )
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_money import (
        RobloxPaidAccessFiatPaidAccessServiceV1Money,
    )


T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1PurchaseDetails:
    """
    Attributes:
        root_place_id (int | Unset):
        purchaser_id (int | Unset):
        status (RobloxPaidAccessFiatPaidAccessServiceV1PurchaseStatus | Unset):
        price_sold (RobloxPaidAccessFiatPaidAccessServiceV1BasePrice | Unset):
        net_amount (RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset):
        created_time (datetime.datetime | None | Unset):
        updated_time (datetime.datetime | None | Unset):
    """

    root_place_id: int | Unset = UNSET
    purchaser_id: int | Unset = UNSET
    status: RobloxPaidAccessFiatPaidAccessServiceV1PurchaseStatus | Unset = UNSET
    price_sold: RobloxPaidAccessFiatPaidAccessServiceV1BasePrice | Unset = UNSET
    net_amount: RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset = UNSET
    created_time: datetime.datetime | None | Unset = UNSET
    updated_time: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        root_place_id = self.root_place_id

        purchaser_id = self.purchaser_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        price_sold: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price_sold, Unset):
            price_sold = self.price_sold.to_dict()

        net_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.net_amount, Unset):
            net_amount = self.net_amount.to_dict()

        created_time: None | str | Unset
        if isinstance(self.created_time, Unset):
            created_time = UNSET
        elif isinstance(self.created_time, datetime.datetime):
            created_time = self.created_time.isoformat()
        else:
            created_time = self.created_time

        updated_time: None | str | Unset
        if isinstance(self.updated_time, Unset):
            updated_time = UNSET
        elif isinstance(self.updated_time, datetime.datetime):
            updated_time = self.updated_time.isoformat()
        else:
            updated_time = self.updated_time

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if root_place_id is not UNSET:
            field_dict["rootPlaceId"] = root_place_id
        if purchaser_id is not UNSET:
            field_dict["purchaserId"] = purchaser_id
        if status is not UNSET:
            field_dict["status"] = status
        if price_sold is not UNSET:
            field_dict["priceSold"] = price_sold
        if net_amount is not UNSET:
            field_dict["netAmount"] = net_amount
        if created_time is not UNSET:
            field_dict["createdTime"] = created_time
        if updated_time is not UNSET:
            field_dict["updatedTime"] = updated_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_base_price import (
            RobloxPaidAccessFiatPaidAccessServiceV1BasePrice,  # noqa: PLC0415
        )
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_money import (
            RobloxPaidAccessFiatPaidAccessServiceV1Money,  # noqa: PLC0415
        )

        d = dict(src_dict)
        root_place_id = d.pop("rootPlaceId", UNSET)

        purchaser_id = d.pop("purchaserId", UNSET)

        _status = d.pop("status", UNSET)
        status: RobloxPaidAccessFiatPaidAccessServiceV1PurchaseStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = RobloxPaidAccessFiatPaidAccessServiceV1PurchaseStatus(_status)

        _price_sold = d.pop("priceSold", UNSET)
        price_sold: RobloxPaidAccessFiatPaidAccessServiceV1BasePrice | Unset
        if isinstance(_price_sold, Unset):
            price_sold = UNSET
        else:
            price_sold = RobloxPaidAccessFiatPaidAccessServiceV1BasePrice.from_dict(_price_sold)

        _net_amount = d.pop("netAmount", UNSET)
        net_amount: RobloxPaidAccessFiatPaidAccessServiceV1Money | Unset
        if isinstance(_net_amount, Unset):
            net_amount = UNSET
        else:
            net_amount = RobloxPaidAccessFiatPaidAccessServiceV1Money.from_dict(_net_amount)

        def _parse_created_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_time_type_0 = datetime.datetime.fromisoformat(data)

                return created_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        created_time = _parse_created_time(d.pop("createdTime", UNSET))

        def _parse_updated_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_time_type_0 = datetime.datetime.fromisoformat(data)

                return updated_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_time = _parse_updated_time(d.pop("updatedTime", UNSET))

        roblox_paid_access_fiat_paid_access_service_v1_purchase_details = cls(
            root_place_id=root_place_id,
            purchaser_id=purchaser_id,
            status=status,
            price_sold=price_sold,
            net_amount=net_amount,
            created_time=created_time,
            updated_time=updated_time,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_purchase_details
