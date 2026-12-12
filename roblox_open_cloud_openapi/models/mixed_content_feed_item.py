from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mixed_content_feed_item_thumbnails_type_0 import MixedContentFeedItemThumbnailsType0


T = TypeVar("T", bound="MixedContentFeedItem")


@_attrs_define
class MixedContentFeedItem:
    """
    Attributes:
        feed_type (None | str | Unset):
        id (None | str | Unset):
        title (None | str | Unset):
        title_key (None | str | Unset):
        description (None | str | Unset):
        description_key (None | str | Unset):
        order (int | Unset):
        thumbnails (MixedContentFeedItemThumbnailsType0 | None | Unset):
        url (None | str | Unset):
        place_id (None | str | Unset):
        universe_id (None | str | Unset):
        duration (None | str | Unset):
        difficulty (None | str | Unset):
        categories (list[str] | None | Unset):
        badge (None | str | Unset):
        author_avatar_url (None | str | Unset):
        author_name (None | str | Unset):
        author_user_id (None | str | Unset):
        created_at_utc_time (None | str | Unset):
        started_at_utc_time (None | str | Unset):
        ended_at_utc_time (None | str | Unset):
        like_count (int | Unset):
        comment_count (int | Unset):
    """

    feed_type: None | str | Unset = UNSET
    id: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    title_key: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    description_key: None | str | Unset = UNSET
    order: int | Unset = UNSET
    thumbnails: MixedContentFeedItemThumbnailsType0 | None | Unset = UNSET
    url: None | str | Unset = UNSET
    place_id: None | str | Unset = UNSET
    universe_id: None | str | Unset = UNSET
    duration: None | str | Unset = UNSET
    difficulty: None | str | Unset = UNSET
    categories: list[str] | None | Unset = UNSET
    badge: None | str | Unset = UNSET
    author_avatar_url: None | str | Unset = UNSET
    author_name: None | str | Unset = UNSET
    author_user_id: None | str | Unset = UNSET
    created_at_utc_time: None | str | Unset = UNSET
    started_at_utc_time: None | str | Unset = UNSET
    ended_at_utc_time: None | str | Unset = UNSET
    like_count: int | Unset = UNSET
    comment_count: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.mixed_content_feed_item_thumbnails_type_0 import MixedContentFeedItemThumbnailsType0  # noqa: PLC0415

        feed_type: None | str | Unset
        if isinstance(self.feed_type, Unset):
            feed_type = UNSET
        else:
            feed_type = self.feed_type

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        title_key: None | str | Unset
        if isinstance(self.title_key, Unset):
            title_key = UNSET
        else:
            title_key = self.title_key

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        description_key: None | str | Unset
        if isinstance(self.description_key, Unset):
            description_key = UNSET
        else:
            description_key = self.description_key

        order = self.order

        thumbnails: dict[str, Any] | None | Unset
        if isinstance(self.thumbnails, Unset):
            thumbnails = UNSET
        elif isinstance(self.thumbnails, MixedContentFeedItemThumbnailsType0):
            thumbnails = self.thumbnails.to_dict()
        else:
            thumbnails = self.thumbnails

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        place_id: None | str | Unset
        if isinstance(self.place_id, Unset):
            place_id = UNSET
        else:
            place_id = self.place_id

        universe_id: None | str | Unset
        if isinstance(self.universe_id, Unset):
            universe_id = UNSET
        else:
            universe_id = self.universe_id

        duration: None | str | Unset
        if isinstance(self.duration, Unset):
            duration = UNSET
        else:
            duration = self.duration

        difficulty: None | str | Unset
        if isinstance(self.difficulty, Unset):
            difficulty = UNSET
        else:
            difficulty = self.difficulty

        categories: list[str] | None | Unset
        if isinstance(self.categories, Unset):
            categories = UNSET
        elif isinstance(self.categories, list):
            categories = self.categories

        else:
            categories = self.categories

        badge: None | str | Unset
        if isinstance(self.badge, Unset):
            badge = UNSET
        else:
            badge = self.badge

        author_avatar_url: None | str | Unset
        if isinstance(self.author_avatar_url, Unset):
            author_avatar_url = UNSET
        else:
            author_avatar_url = self.author_avatar_url

        author_name: None | str | Unset
        if isinstance(self.author_name, Unset):
            author_name = UNSET
        else:
            author_name = self.author_name

        author_user_id: None | str | Unset
        if isinstance(self.author_user_id, Unset):
            author_user_id = UNSET
        else:
            author_user_id = self.author_user_id

        created_at_utc_time: None | str | Unset
        if isinstance(self.created_at_utc_time, Unset):
            created_at_utc_time = UNSET
        else:
            created_at_utc_time = self.created_at_utc_time

        started_at_utc_time: None | str | Unset
        if isinstance(self.started_at_utc_time, Unset):
            started_at_utc_time = UNSET
        else:
            started_at_utc_time = self.started_at_utc_time

        ended_at_utc_time: None | str | Unset
        if isinstance(self.ended_at_utc_time, Unset):
            ended_at_utc_time = UNSET
        else:
            ended_at_utc_time = self.ended_at_utc_time

        like_count = self.like_count

        comment_count = self.comment_count

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if feed_type is not UNSET:
            field_dict["feedType"] = feed_type
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if title_key is not UNSET:
            field_dict["titleKey"] = title_key
        if description is not UNSET:
            field_dict["description"] = description
        if description_key is not UNSET:
            field_dict["descriptionKey"] = description_key
        if order is not UNSET:
            field_dict["order"] = order
        if thumbnails is not UNSET:
            field_dict["thumbnails"] = thumbnails
        if url is not UNSET:
            field_dict["url"] = url
        if place_id is not UNSET:
            field_dict["placeId"] = place_id
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if duration is not UNSET:
            field_dict["duration"] = duration
        if difficulty is not UNSET:
            field_dict["difficulty"] = difficulty
        if categories is not UNSET:
            field_dict["categories"] = categories
        if badge is not UNSET:
            field_dict["badge"] = badge
        if author_avatar_url is not UNSET:
            field_dict["authorAvatarUrl"] = author_avatar_url
        if author_name is not UNSET:
            field_dict["authorName"] = author_name
        if author_user_id is not UNSET:
            field_dict["authorUserId"] = author_user_id
        if created_at_utc_time is not UNSET:
            field_dict["createdAtUtcTime"] = created_at_utc_time
        if started_at_utc_time is not UNSET:
            field_dict["startedAtUtcTime"] = started_at_utc_time
        if ended_at_utc_time is not UNSET:
            field_dict["endedAtUtcTime"] = ended_at_utc_time
        if like_count is not UNSET:
            field_dict["likeCount"] = like_count
        if comment_count is not UNSET:
            field_dict["commentCount"] = comment_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mixed_content_feed_item_thumbnails_type_0 import MixedContentFeedItemThumbnailsType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_feed_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        feed_type = _parse_feed_type(d.pop("feedType", UNSET))

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        def _parse_title_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title_key = _parse_title_key(d.pop("titleKey", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_description_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description_key = _parse_description_key(d.pop("descriptionKey", UNSET))

        order = d.pop("order", UNSET)

        def _parse_thumbnails(data: object) -> MixedContentFeedItemThumbnailsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                thumbnails_type_0 = MixedContentFeedItemThumbnailsType0.from_dict(data)

                return thumbnails_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MixedContentFeedItemThumbnailsType0 | None | Unset, data)

        thumbnails = _parse_thumbnails(d.pop("thumbnails", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        def _parse_place_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        place_id = _parse_place_id(d.pop("placeId", UNSET))

        def _parse_universe_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        universe_id = _parse_universe_id(d.pop("universeId", UNSET))

        def _parse_duration(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        duration = _parse_duration(d.pop("duration", UNSET))

        def _parse_difficulty(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        difficulty = _parse_difficulty(d.pop("difficulty", UNSET))

        def _parse_categories(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                categories_type_0 = cast(list[str], data)

                return categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        categories = _parse_categories(d.pop("categories", UNSET))

        def _parse_badge(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        badge = _parse_badge(d.pop("badge", UNSET))

        def _parse_author_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        author_avatar_url = _parse_author_avatar_url(d.pop("authorAvatarUrl", UNSET))

        def _parse_author_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        author_name = _parse_author_name(d.pop("authorName", UNSET))

        def _parse_author_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        author_user_id = _parse_author_user_id(d.pop("authorUserId", UNSET))

        def _parse_created_at_utc_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at_utc_time = _parse_created_at_utc_time(d.pop("createdAtUtcTime", UNSET))

        def _parse_started_at_utc_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        started_at_utc_time = _parse_started_at_utc_time(d.pop("startedAtUtcTime", UNSET))

        def _parse_ended_at_utc_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ended_at_utc_time = _parse_ended_at_utc_time(d.pop("endedAtUtcTime", UNSET))

        like_count = d.pop("likeCount", UNSET)

        comment_count = d.pop("commentCount", UNSET)

        mixed_content_feed_item = cls(
            feed_type=feed_type,
            id=id,
            title=title,
            title_key=title_key,
            description=description,
            description_key=description_key,
            order=order,
            thumbnails=thumbnails,
            url=url,
            place_id=place_id,
            universe_id=universe_id,
            duration=duration,
            difficulty=difficulty,
            categories=categories,
            badge=badge,
            author_avatar_url=author_avatar_url,
            author_name=author_name,
            author_user_id=author_user_id,
            created_at_utc_time=created_at_utc_time,
            started_at_utc_time=started_at_utc_time,
            ended_at_utc_time=ended_at_utc_time,
            like_count=like_count,
            comment_count=comment_count,
        )

        return mixed_content_feed_item
