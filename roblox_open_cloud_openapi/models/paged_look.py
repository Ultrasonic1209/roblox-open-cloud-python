from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.look_type import LookType
from ..models.moderation_status import ModerationStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.display_properties import DisplayProperties
    from ..models.paged_look_item import PagedLookItem


T = TypeVar("T", bound="PagedLook")


@_attrs_define
class PagedLook:
    """A look as returned by the list endpoints, with fewer details than a full look.

    Attributes:
        look_id (None | str | Unset): ID of the look, as a string.
        moderation_status (ModerationStatus | Unset):
        display_properties (DisplayProperties | None | Unset): Display properties for thumbnail rendering.
        look_type (LookType | Unset):
        assets (list[PagedLookItem] | None | Unset): The assets in this look.
            The assets that are part of bundles will not appear here.
        bundles (list[PagedLookItem] | None | Unset): The bundles in this look.
        total_value (int | None | Unset): How much the entire look would cost if user did not own a single item within
            the look.
        name (None | str | Unset): Name of the look, localized.
        created_time (datetime.datetime | Unset): Time in UTC the look was created.
        updated_time (datetime.datetime | Unset): Time in UTC the look was last updated.
        outfit_id (int | None | Unset): The outfit id associated with this look.
        eligible_for_free_avatar (bool | None | Unset): Whether this look passes the free-avatar link validation
            (asset/bundle creatorship,
            no limited items, not moderated) for a given target universe. Populated only when the
            caller supplies a universe id; otherwise
            `null` (not evaluated).
    """

    look_id: None | str | Unset = UNSET
    moderation_status: ModerationStatus | Unset = UNSET
    display_properties: DisplayProperties | None | Unset = UNSET
    look_type: LookType | Unset = UNSET
    assets: list[PagedLookItem] | None | Unset = UNSET
    bundles: list[PagedLookItem] | None | Unset = UNSET
    total_value: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    outfit_id: int | None | Unset = UNSET
    eligible_for_free_avatar: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.display_properties import DisplayProperties  # noqa: PLC0415

        look_id: None | str | Unset
        if isinstance(self.look_id, Unset):
            look_id = UNSET
        else:
            look_id = self.look_id

        moderation_status: str | Unset = UNSET
        if not isinstance(self.moderation_status, Unset):
            moderation_status = self.moderation_status.value

        display_properties: dict[str, Any] | None | Unset
        if isinstance(self.display_properties, Unset):
            display_properties = UNSET
        elif isinstance(self.display_properties, DisplayProperties):
            display_properties = self.display_properties.to_dict()
        else:
            display_properties = self.display_properties

        look_type: str | Unset = UNSET
        if not isinstance(self.look_type, Unset):
            look_type = self.look_type.value

        assets: list[dict[str, Any]] | None | Unset
        if isinstance(self.assets, Unset):
            assets = UNSET
        elif isinstance(self.assets, list):
            assets = []
            for assets_type_0_item_data in self.assets:
                assets_type_0_item = assets_type_0_item_data.to_dict()
                assets.append(assets_type_0_item)

        else:
            assets = self.assets

        bundles: list[dict[str, Any]] | None | Unset
        if isinstance(self.bundles, Unset):
            bundles = UNSET
        elif isinstance(self.bundles, list):
            bundles = []
            for bundles_type_0_item_data in self.bundles:
                bundles_type_0_item = bundles_type_0_item_data.to_dict()
                bundles.append(bundles_type_0_item)

        else:
            bundles = self.bundles

        total_value: int | None | Unset
        if isinstance(self.total_value, Unset):
            total_value = UNSET
        else:
            total_value = self.total_value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        outfit_id: int | None | Unset
        if isinstance(self.outfit_id, Unset):
            outfit_id = UNSET
        else:
            outfit_id = self.outfit_id

        eligible_for_free_avatar: bool | None | Unset
        if isinstance(self.eligible_for_free_avatar, Unset):
            eligible_for_free_avatar = UNSET
        else:
            eligible_for_free_avatar = self.eligible_for_free_avatar

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if look_id is not UNSET:
            field_dict["lookId"] = look_id
        if moderation_status is not UNSET:
            field_dict["moderationStatus"] = moderation_status
        if display_properties is not UNSET:
            field_dict["displayProperties"] = display_properties
        if look_type is not UNSET:
            field_dict["lookType"] = look_type
        if assets is not UNSET:
            field_dict["assets"] = assets
        if bundles is not UNSET:
            field_dict["bundles"] = bundles
        if total_value is not UNSET:
            field_dict["totalValue"] = total_value
        if name is not UNSET:
            field_dict["name"] = name
        if created_time is not UNSET:
            field_dict["createdTime"] = created_time
        if updated_time is not UNSET:
            field_dict["updatedTime"] = updated_time
        if outfit_id is not UNSET:
            field_dict["outfitId"] = outfit_id
        if eligible_for_free_avatar is not UNSET:
            field_dict["eligibleForFreeAvatar"] = eligible_for_free_avatar

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.display_properties import DisplayProperties  # noqa: PLC0415
        from ..models.paged_look_item import PagedLookItem  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_look_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        look_id = _parse_look_id(d.pop("lookId", UNSET))

        _moderation_status = d.pop("moderationStatus", UNSET)
        moderation_status: ModerationStatus | Unset
        if isinstance(_moderation_status, Unset):
            moderation_status = UNSET
        else:
            moderation_status = ModerationStatus(_moderation_status)

        def _parse_display_properties(data: object) -> DisplayProperties | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                display_properties_type_1 = DisplayProperties.from_dict(data)

                return display_properties_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DisplayProperties | None | Unset, data)

        display_properties = _parse_display_properties(d.pop("displayProperties", UNSET))

        _look_type = d.pop("lookType", UNSET)
        look_type: LookType | Unset
        if isinstance(_look_type, Unset):
            look_type = UNSET
        else:
            look_type = LookType(_look_type)

        def _parse_assets(data: object) -> list[PagedLookItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assets_type_0 = []
                _assets_type_0 = data
                for assets_type_0_item_data in _assets_type_0:
                    assets_type_0_item = PagedLookItem.from_dict(assets_type_0_item_data)

                    assets_type_0.append(assets_type_0_item)

                return assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PagedLookItem] | None | Unset, data)

        assets = _parse_assets(d.pop("assets", UNSET))

        def _parse_bundles(data: object) -> list[PagedLookItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                bundles_type_0 = []
                _bundles_type_0 = data
                for bundles_type_0_item_data in _bundles_type_0:
                    bundles_type_0_item = PagedLookItem.from_dict(bundles_type_0_item_data)

                    bundles_type_0.append(bundles_type_0_item)

                return bundles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PagedLookItem] | None | Unset, data)

        bundles = _parse_bundles(d.pop("bundles", UNSET))

        def _parse_total_value(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_value = _parse_total_value(d.pop("totalValue", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        _created_time = d.pop("createdTime", UNSET)
        created_time: datetime.datetime | Unset
        if isinstance(_created_time, Unset):
            created_time = UNSET
        else:
            created_time = datetime.datetime.fromisoformat(_created_time)

        _updated_time = d.pop("updatedTime", UNSET)
        updated_time: datetime.datetime | Unset
        if isinstance(_updated_time, Unset):
            updated_time = UNSET
        else:
            updated_time = datetime.datetime.fromisoformat(_updated_time)

        def _parse_outfit_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        outfit_id = _parse_outfit_id(d.pop("outfitId", UNSET))

        def _parse_eligible_for_free_avatar(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        eligible_for_free_avatar = _parse_eligible_for_free_avatar(d.pop("eligibleForFreeAvatar", UNSET))

        paged_look = cls(
            look_id=look_id,
            moderation_status=moderation_status,
            display_properties=display_properties,
            look_type=look_type,
            assets=assets,
            bundles=bundles,
            total_value=total_value,
            name=name,
            created_time=created_time,
            updated_time=updated_time,
            outfit_id=outfit_id,
            eligible_for_free_avatar=eligible_for_free_avatar,
        )

        return paged_look
