from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.look_type import LookType
from ..models.moderation_status import ModerationStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avatar_properties import AvatarProperties
    from ..models.display_properties import DisplayProperties
    from ..models.look_api_creator import LookApiCreator
    from ..models.look_item_detail_v2 import LookItemDetailV2


T = TypeVar("T", bound="LookDetailV2")


@_attrs_define
class LookDetailV2:
    """Look complete with details required for purchase.

    Attributes:
        look_id (None | str | Unset): ID of the look, as a string.
        items (list[LookItemDetailV2] | None | Unset): The assets and bundles in this look.
        curator (LookApiCreator | None | Unset): The curator of the look.
        total_value (int | Unset): How much the entire look would cost if user did not own a single item within the
            look.
        total_price (int | Unset): Total price in Robux.
            How much the entire look would cost for this particular user who may own certain assets within the look.
        favorite_count (int | Unset): How many users favorited this item
        avatar_properties (AvatarProperties | None | Unset): Avatar properties of the look.
        created_time (datetime.datetime | Unset): Time in UTC the look was created.
        updated_time (datetime.datetime | Unset): Time in UTC the look was last updated.
        look_type (LookType | Unset):
        moderation_status (ModerationStatus | Unset):
        name (None | str | Unset): Name of the look, localized.
        description (None | str | Unset): Description of the look, localized.
        display_properties (DisplayProperties | None | Unset): Display properties for thumbnail rendering.
        creating_universe_id (int | None | Unset): The experience (universe) a makeup look was created in. Null for
            other looks.
        root_place_id (int | None | Unset): Root place ID of the experience a makeup look was created in, for linking to
            it
            (https://www.roblox.com/games/{rootPlaceId}). Null for other looks, or when it can't be found.
        universe_name (None | str | Unset): Display name of the experience a makeup look was created in. Null for other
            looks, or when it
            can't be found.
        outfit_id (int | None | Unset): The outfit id associated with this look.
    """

    look_id: None | str | Unset = UNSET
    items: list[LookItemDetailV2] | None | Unset = UNSET
    curator: LookApiCreator | None | Unset = UNSET
    total_value: int | Unset = UNSET
    total_price: int | Unset = UNSET
    favorite_count: int | Unset = UNSET
    avatar_properties: AvatarProperties | None | Unset = UNSET
    created_time: datetime.datetime | Unset = UNSET
    updated_time: datetime.datetime | Unset = UNSET
    look_type: LookType | Unset = UNSET
    moderation_status: ModerationStatus | Unset = UNSET
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    display_properties: DisplayProperties | None | Unset = UNSET
    creating_universe_id: int | None | Unset = UNSET
    root_place_id: int | None | Unset = UNSET
    universe_name: None | str | Unset = UNSET
    outfit_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.avatar_properties import AvatarProperties  # noqa: PLC0415
        from ..models.display_properties import DisplayProperties  # noqa: PLC0415
        from ..models.look_api_creator import LookApiCreator  # noqa: PLC0415

        look_id: None | str | Unset
        if isinstance(self.look_id, Unset):
            look_id = UNSET
        else:
            look_id = self.look_id

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        curator: dict[str, Any] | None | Unset
        if isinstance(self.curator, Unset):
            curator = UNSET
        elif isinstance(self.curator, LookApiCreator):
            curator = self.curator.to_dict()
        else:
            curator = self.curator

        total_value = self.total_value

        total_price = self.total_price

        favorite_count = self.favorite_count

        avatar_properties: dict[str, Any] | None | Unset
        if isinstance(self.avatar_properties, Unset):
            avatar_properties = UNSET
        elif isinstance(self.avatar_properties, AvatarProperties):
            avatar_properties = self.avatar_properties.to_dict()
        else:
            avatar_properties = self.avatar_properties

        created_time: str | Unset = UNSET
        if not isinstance(self.created_time, Unset):
            created_time = self.created_time.isoformat()

        updated_time: str | Unset = UNSET
        if not isinstance(self.updated_time, Unset):
            updated_time = self.updated_time.isoformat()

        look_type: str | Unset = UNSET
        if not isinstance(self.look_type, Unset):
            look_type = self.look_type.value

        moderation_status: str | Unset = UNSET
        if not isinstance(self.moderation_status, Unset):
            moderation_status = self.moderation_status.value

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        display_properties: dict[str, Any] | None | Unset
        if isinstance(self.display_properties, Unset):
            display_properties = UNSET
        elif isinstance(self.display_properties, DisplayProperties):
            display_properties = self.display_properties.to_dict()
        else:
            display_properties = self.display_properties

        creating_universe_id: int | None | Unset
        if isinstance(self.creating_universe_id, Unset):
            creating_universe_id = UNSET
        else:
            creating_universe_id = self.creating_universe_id

        root_place_id: int | None | Unset
        if isinstance(self.root_place_id, Unset):
            root_place_id = UNSET
        else:
            root_place_id = self.root_place_id

        universe_name: None | str | Unset
        if isinstance(self.universe_name, Unset):
            universe_name = UNSET
        else:
            universe_name = self.universe_name

        outfit_id: int | None | Unset
        if isinstance(self.outfit_id, Unset):
            outfit_id = UNSET
        else:
            outfit_id = self.outfit_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if look_id is not UNSET:
            field_dict["lookId"] = look_id
        if items is not UNSET:
            field_dict["items"] = items
        if curator is not UNSET:
            field_dict["curator"] = curator
        if total_value is not UNSET:
            field_dict["totalValue"] = total_value
        if total_price is not UNSET:
            field_dict["totalPrice"] = total_price
        if favorite_count is not UNSET:
            field_dict["favoriteCount"] = favorite_count
        if avatar_properties is not UNSET:
            field_dict["avatarProperties"] = avatar_properties
        if created_time is not UNSET:
            field_dict["createdTime"] = created_time
        if updated_time is not UNSET:
            field_dict["updatedTime"] = updated_time
        if look_type is not UNSET:
            field_dict["lookType"] = look_type
        if moderation_status is not UNSET:
            field_dict["moderationStatus"] = moderation_status
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if display_properties is not UNSET:
            field_dict["displayProperties"] = display_properties
        if creating_universe_id is not UNSET:
            field_dict["creatingUniverseId"] = creating_universe_id
        if root_place_id is not UNSET:
            field_dict["rootPlaceId"] = root_place_id
        if universe_name is not UNSET:
            field_dict["universeName"] = universe_name
        if outfit_id is not UNSET:
            field_dict["outfitId"] = outfit_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avatar_properties import AvatarProperties  # noqa: PLC0415
        from ..models.display_properties import DisplayProperties  # noqa: PLC0415
        from ..models.look_api_creator import LookApiCreator  # noqa: PLC0415
        from ..models.look_item_detail_v2 import LookItemDetailV2  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_look_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        look_id = _parse_look_id(d.pop("lookId", UNSET))

        def _parse_items(data: object) -> list[LookItemDetailV2] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = LookItemDetailV2.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LookItemDetailV2] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))

        def _parse_curator(data: object) -> LookApiCreator | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                curator_type_1 = LookApiCreator.from_dict(data)

                return curator_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LookApiCreator | None | Unset, data)

        curator = _parse_curator(d.pop("curator", UNSET))

        total_value = d.pop("totalValue", UNSET)

        total_price = d.pop("totalPrice", UNSET)

        favorite_count = d.pop("favoriteCount", UNSET)

        def _parse_avatar_properties(data: object) -> AvatarProperties | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                avatar_properties_type_1 = AvatarProperties.from_dict(data)

                return avatar_properties_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AvatarProperties | None | Unset, data)

        avatar_properties = _parse_avatar_properties(d.pop("avatarProperties", UNSET))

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

        _look_type = d.pop("lookType", UNSET)
        look_type: LookType | Unset
        if isinstance(_look_type, Unset):
            look_type = UNSET
        else:
            look_type = LookType(_look_type)

        _moderation_status = d.pop("moderationStatus", UNSET)
        moderation_status: ModerationStatus | Unset
        if isinstance(_moderation_status, Unset):
            moderation_status = UNSET
        else:
            moderation_status = ModerationStatus(_moderation_status)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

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

        def _parse_creating_universe_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        creating_universe_id = _parse_creating_universe_id(d.pop("creatingUniverseId", UNSET))

        def _parse_root_place_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        root_place_id = _parse_root_place_id(d.pop("rootPlaceId", UNSET))

        def _parse_universe_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        universe_name = _parse_universe_name(d.pop("universeName", UNSET))

        def _parse_outfit_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        outfit_id = _parse_outfit_id(d.pop("outfitId", UNSET))

        look_detail_v2 = cls(
            look_id=look_id,
            items=items,
            curator=curator,
            total_value=total_value,
            total_price=total_price,
            favorite_count=favorite_count,
            avatar_properties=avatar_properties,
            created_time=created_time,
            updated_time=updated_time,
            look_type=look_type,
            moderation_status=moderation_status,
            name=name,
            description=description,
            display_properties=display_properties,
            creating_universe_id=creating_universe_id,
            root_place_id=root_place_id,
            universe_name=universe_name,
            outfit_id=outfit_id,
        )

        return look_detail_v2
