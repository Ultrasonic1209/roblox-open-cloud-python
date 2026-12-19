from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_paid_access_fiat_paid_access_service_v1_moderation_status import (
    RobloxPaidAccessFiatPaidAccessServiceV1ModerationStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.fiat_paid_access_service_roblox_global_ids_v1_entity_id import (
        FiatPaidAccessServiceRobloxGlobalIdsV1EntityId,
    )
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_localized_price import (
        RobloxPaidAccessFiatPaidAccessServiceV1LocalizedPrice,
    )


T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct:
    """
    Attributes:
        root_place_id (int | Unset):
        seller (FiatPaidAccessServiceRobloxGlobalIdsV1EntityId | Unset):
        moderation_status (RobloxPaidAccessFiatPaidAccessServiceV1ModerationStatus | Unset):
        is_active (bool | Unset):
        price (RobloxPaidAccessFiatPaidAccessServiceV1LocalizedPrice | Unset):
        product_name (None | str | Unset):
        created_time (datetime.datetime | None | Unset):
        updated_time (datetime.datetime | None | Unset):
        demo_mode_enabled (bool | Unset):
        last_demo_mode_changed_time (datetime.datetime | None | Unset):
    """

    root_place_id: int | Unset = UNSET
    seller: FiatPaidAccessServiceRobloxGlobalIdsV1EntityId | Unset = UNSET
    moderation_status: RobloxPaidAccessFiatPaidAccessServiceV1ModerationStatus | Unset = UNSET
    is_active: bool | Unset = UNSET
    price: RobloxPaidAccessFiatPaidAccessServiceV1LocalizedPrice | Unset = UNSET
    product_name: None | str | Unset = UNSET
    created_time: datetime.datetime | None | Unset = UNSET
    updated_time: datetime.datetime | None | Unset = UNSET
    demo_mode_enabled: bool | Unset = UNSET
    last_demo_mode_changed_time: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        root_place_id = self.root_place_id

        seller: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seller, Unset):
            seller = self.seller.to_dict()

        moderation_status: str | Unset = UNSET
        if not isinstance(self.moderation_status, Unset):
            moderation_status = self.moderation_status.value

        is_active = self.is_active

        price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price, Unset):
            price = self.price.to_dict()

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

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

        demo_mode_enabled = self.demo_mode_enabled

        last_demo_mode_changed_time: None | str | Unset
        if isinstance(self.last_demo_mode_changed_time, Unset):
            last_demo_mode_changed_time = UNSET
        elif isinstance(self.last_demo_mode_changed_time, datetime.datetime):
            last_demo_mode_changed_time = self.last_demo_mode_changed_time.isoformat()
        else:
            last_demo_mode_changed_time = self.last_demo_mode_changed_time

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if root_place_id is not UNSET:
            field_dict["rootPlaceId"] = root_place_id
        if seller is not UNSET:
            field_dict["seller"] = seller
        if moderation_status is not UNSET:
            field_dict["moderationStatus"] = moderation_status
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if price is not UNSET:
            field_dict["price"] = price
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if created_time is not UNSET:
            field_dict["createdTime"] = created_time
        if updated_time is not UNSET:
            field_dict["updatedTime"] = updated_time
        if demo_mode_enabled is not UNSET:
            field_dict["demoModeEnabled"] = demo_mode_enabled
        if last_demo_mode_changed_time is not UNSET:
            field_dict["lastDemoModeChangedTime"] = last_demo_mode_changed_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.fiat_paid_access_service_roblox_global_ids_v1_entity_id import (
            FiatPaidAccessServiceRobloxGlobalIdsV1EntityId,  # noqa: PLC0415
        )
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_localized_price import (
            RobloxPaidAccessFiatPaidAccessServiceV1LocalizedPrice,  # noqa: PLC0415
        )

        d = dict(src_dict)
        root_place_id = d.pop("rootPlaceId", UNSET)

        _seller = d.pop("seller", UNSET)
        seller: FiatPaidAccessServiceRobloxGlobalIdsV1EntityId | Unset
        if isinstance(_seller, Unset):
            seller = UNSET
        else:
            seller = FiatPaidAccessServiceRobloxGlobalIdsV1EntityId.from_dict(_seller)

        _moderation_status = d.pop("moderationStatus", UNSET)
        moderation_status: RobloxPaidAccessFiatPaidAccessServiceV1ModerationStatus | Unset
        if isinstance(_moderation_status, Unset):
            moderation_status = UNSET
        else:
            moderation_status = RobloxPaidAccessFiatPaidAccessServiceV1ModerationStatus(_moderation_status)

        is_active = d.pop("isActive", UNSET)

        _price = d.pop("price", UNSET)
        price: RobloxPaidAccessFiatPaidAccessServiceV1LocalizedPrice | Unset
        if isinstance(_price, Unset):
            price = UNSET
        else:
            price = RobloxPaidAccessFiatPaidAccessServiceV1LocalizedPrice.from_dict(_price)

        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))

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

        demo_mode_enabled = d.pop("demoModeEnabled", UNSET)

        def _parse_last_demo_mode_changed_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_demo_mode_changed_time_type_0 = datetime.datetime.fromisoformat(data)

                return last_demo_mode_changed_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_demo_mode_changed_time = _parse_last_demo_mode_changed_time(d.pop("lastDemoModeChangedTime", UNSET))

        roblox_paid_access_fiat_paid_access_service_v1_fiat_paid_access_product = cls(
            root_place_id=root_place_id,
            seller=seller,
            moderation_status=moderation_status,
            is_active=is_active,
            price=price,
            product_name=product_name,
            created_time=created_time,
            updated_time=updated_time,
            demo_mode_enabled=demo_mode_enabled,
            last_demo_mode_changed_time=last_demo_mode_changed_time,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_fiat_paid_access_product
