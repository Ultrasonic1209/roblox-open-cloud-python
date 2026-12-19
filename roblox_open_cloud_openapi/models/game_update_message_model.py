from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GameUpdateMessageModel")


@_attrs_define
class GameUpdateMessageModel:
    """Model for a game update message.

    Attributes:
        universe_id (int | Unset): ID of the game.
        created_on (datetime.datetime | Unset): Creation date of the update message.
        created_on_key (None | str | Unset): Key of Creation date ticks (dynamo table sort key).
        creator_type (None | str | Unset): Type of the creator entity of the update message: user, group, etc.
        creator_id (int | Unset): ID of the creator entity (user, group, etc) creating the update message.
        creator_name (None | str | Unset): Name of the creator entity.
        expired_on (datetime.datetime | None | Unset): Expiration date/time of the update message.
        content (None | str | Unset): Content of the update message.
        impressions (int | Unset): Number of impressions of the update message.
        plays (int | Unset): Number of plays of the update message.
        unfollows (int | Unset): Number of unfollows of the update message.
    """

    universe_id: int | Unset = UNSET
    created_on: datetime.datetime | Unset = UNSET
    created_on_key: None | str | Unset = UNSET
    creator_type: None | str | Unset = UNSET
    creator_id: int | Unset = UNSET
    creator_name: None | str | Unset = UNSET
    expired_on: datetime.datetime | None | Unset = UNSET
    content: None | str | Unset = UNSET
    impressions: int | Unset = UNSET
    plays: int | Unset = UNSET
    unfollows: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        created_on: str | Unset = UNSET
        if not isinstance(self.created_on, Unset):
            created_on = self.created_on.isoformat()

        created_on_key: None | str | Unset
        if isinstance(self.created_on_key, Unset):
            created_on_key = UNSET
        else:
            created_on_key = self.created_on_key

        creator_type: None | str | Unset
        if isinstance(self.creator_type, Unset):
            creator_type = UNSET
        else:
            creator_type = self.creator_type

        creator_id = self.creator_id

        creator_name: None | str | Unset
        if isinstance(self.creator_name, Unset):
            creator_name = UNSET
        else:
            creator_name = self.creator_name

        expired_on: None | str | Unset
        if isinstance(self.expired_on, Unset):
            expired_on = UNSET
        elif isinstance(self.expired_on, datetime.datetime):
            expired_on = self.expired_on.isoformat()
        else:
            expired_on = self.expired_on

        content: None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        else:
            content = self.content

        impressions = self.impressions

        plays = self.plays

        unfollows = self.unfollows

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if created_on is not UNSET:
            field_dict["createdOn"] = created_on
        if created_on_key is not UNSET:
            field_dict["createdOnKey"] = created_on_key
        if creator_type is not UNSET:
            field_dict["creatorType"] = creator_type
        if creator_id is not UNSET:
            field_dict["creatorId"] = creator_id
        if creator_name is not UNSET:
            field_dict["creatorName"] = creator_name
        if expired_on is not UNSET:
            field_dict["expiredOn"] = expired_on
        if content is not UNSET:
            field_dict["content"] = content
        if impressions is not UNSET:
            field_dict["impressions"] = impressions
        if plays is not UNSET:
            field_dict["plays"] = plays
        if unfollows is not UNSET:
            field_dict["unfollows"] = unfollows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        _created_on = d.pop("createdOn", UNSET)
        created_on: datetime.datetime | Unset
        if isinstance(_created_on, Unset):
            created_on = UNSET
        else:
            created_on = datetime.datetime.fromisoformat(_created_on)

        def _parse_created_on_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_on_key = _parse_created_on_key(d.pop("createdOnKey", UNSET))

        def _parse_creator_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        creator_type = _parse_creator_type(d.pop("creatorType", UNSET))

        creator_id = d.pop("creatorId", UNSET)

        def _parse_creator_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        creator_name = _parse_creator_name(d.pop("creatorName", UNSET))

        def _parse_expired_on(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expired_on_type_0 = datetime.datetime.fromisoformat(data)

                return expired_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expired_on = _parse_expired_on(d.pop("expiredOn", UNSET))

        def _parse_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content = _parse_content(d.pop("content", UNSET))

        impressions = d.pop("impressions", UNSET)

        plays = d.pop("plays", UNSET)

        unfollows = d.pop("unfollows", UNSET)

        game_update_message_model = cls(
            universe_id=universe_id,
            created_on=created_on,
            created_on_key=created_on_key,
            creator_type=creator_type,
            creator_id=creator_id,
            creator_name=creator_name,
            expired_on=expired_on,
            content=content,
            impressions=impressions,
            plays=plays,
            unfollows=unfollows,
        )

        return game_update_message_model
