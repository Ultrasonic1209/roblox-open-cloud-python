from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.changelog_source import ChangelogSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.changelog_link import ChangelogLink


T = TypeVar("T", bound="ChangelogPost")


@_attrs_define
class ChangelogPost:
    """A changelog post returned by the Updates API.

    Attributes:
        id (None | str | Unset): Gets or sets the post ID.
        title (None | str | Unset): Gets or sets the post title.
        user_date (datetime.datetime | Unset): Gets or sets the creator-facing "visible from" date.
        created_at (datetime.datetime | Unset): Gets or sets the upstream creation timestamp.
        updated_at (datetime.datetime | Unset): Gets or sets the upstream last-updated timestamp.
        key_takeaways (None | str | Unset): Gets or sets the key takeaways content.
        primary_link_url (None | str | Unset): Gets or sets the primary link URL.
        primary_link_label (None | str | Unset): Gets or sets the primary link label.
        secondary_links (list[ChangelogLink] | None | Unset): Gets or sets the secondary links.
        like_count (int | None | Unset): Gets or sets the like count.
        post_count (int | None | Unset): Gets or sets the comment/reply count.
        author (None | str | Unset): Gets or sets the author display name.
        views (int | None | Unset): Gets or sets the view count.
        attachment_url (None | str | Unset): Gets or sets the attachment URL.
        attachment_youtube_url (None | str | Unset): Gets or sets the YouTube attachment URL.
        source (ChangelogSource | Unset): The upstream source for a changelog post.
        post_post_id (None | str | Unset): Gets or sets the associated source post ID.
        tags (list[str] | None | Unset): Gets or sets the tags.
    """

    id: None | str | Unset = UNSET
    title: None | str | Unset = UNSET
    user_date: datetime.datetime | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    key_takeaways: None | str | Unset = UNSET
    primary_link_url: None | str | Unset = UNSET
    primary_link_label: None | str | Unset = UNSET
    secondary_links: list[ChangelogLink] | None | Unset = UNSET
    like_count: int | None | Unset = UNSET
    post_count: int | None | Unset = UNSET
    author: None | str | Unset = UNSET
    views: int | None | Unset = UNSET
    attachment_url: None | str | Unset = UNSET
    attachment_youtube_url: None | str | Unset = UNSET
    source: ChangelogSource | Unset = UNSET
    post_post_id: None | str | Unset = UNSET
    tags: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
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

        user_date: str | Unset = UNSET
        if not isinstance(self.user_date, Unset):
            user_date = self.user_date.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        key_takeaways: None | str | Unset
        if isinstance(self.key_takeaways, Unset):
            key_takeaways = UNSET
        else:
            key_takeaways = self.key_takeaways

        primary_link_url: None | str | Unset
        if isinstance(self.primary_link_url, Unset):
            primary_link_url = UNSET
        else:
            primary_link_url = self.primary_link_url

        primary_link_label: None | str | Unset
        if isinstance(self.primary_link_label, Unset):
            primary_link_label = UNSET
        else:
            primary_link_label = self.primary_link_label

        secondary_links: list[dict[str, Any]] | None | Unset
        if isinstance(self.secondary_links, Unset):
            secondary_links = UNSET
        elif isinstance(self.secondary_links, list):
            secondary_links = []
            for secondary_links_type_0_item_data in self.secondary_links:
                secondary_links_type_0_item = secondary_links_type_0_item_data.to_dict()
                secondary_links.append(secondary_links_type_0_item)

        else:
            secondary_links = self.secondary_links

        like_count: int | None | Unset
        if isinstance(self.like_count, Unset):
            like_count = UNSET
        else:
            like_count = self.like_count

        post_count: int | None | Unset
        if isinstance(self.post_count, Unset):
            post_count = UNSET
        else:
            post_count = self.post_count

        author: None | str | Unset
        if isinstance(self.author, Unset):
            author = UNSET
        else:
            author = self.author

        views: int | None | Unset
        if isinstance(self.views, Unset):
            views = UNSET
        else:
            views = self.views

        attachment_url: None | str | Unset
        if isinstance(self.attachment_url, Unset):
            attachment_url = UNSET
        else:
            attachment_url = self.attachment_url

        attachment_youtube_url: None | str | Unset
        if isinstance(self.attachment_youtube_url, Unset):
            attachment_youtube_url = UNSET
        else:
            attachment_youtube_url = self.attachment_youtube_url

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        post_post_id: None | str | Unset
        if isinstance(self.post_post_id, Unset):
            post_post_id = UNSET
        else:
            post_post_id = self.post_post_id

        tags: list[str] | None | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        elif isinstance(self.tags, list):
            tags = self.tags

        else:
            tags = self.tags

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if user_date is not UNSET:
            field_dict["userDate"] = user_date
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if key_takeaways is not UNSET:
            field_dict["keyTakeaways"] = key_takeaways
        if primary_link_url is not UNSET:
            field_dict["primaryLinkUrl"] = primary_link_url
        if primary_link_label is not UNSET:
            field_dict["primaryLinkLabel"] = primary_link_label
        if secondary_links is not UNSET:
            field_dict["secondaryLinks"] = secondary_links
        if like_count is not UNSET:
            field_dict["likeCount"] = like_count
        if post_count is not UNSET:
            field_dict["postCount"] = post_count
        if author is not UNSET:
            field_dict["author"] = author
        if views is not UNSET:
            field_dict["views"] = views
        if attachment_url is not UNSET:
            field_dict["attachmentUrl"] = attachment_url
        if attachment_youtube_url is not UNSET:
            field_dict["attachmentYoutubeUrl"] = attachment_youtube_url
        if source is not UNSET:
            field_dict["source"] = source
        if post_post_id is not UNSET:
            field_dict["postPostId"] = post_post_id
        if tags is not UNSET:
            field_dict["tags"] = tags

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.changelog_link import ChangelogLink  # noqa: PLC0415

        d = dict(src_dict)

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

        _user_date = d.pop("userDate", UNSET)
        user_date: datetime.datetime | Unset
        if isinstance(_user_date, Unset):
            user_date = UNSET
        else:
            user_date = datetime.datetime.fromisoformat(_user_date)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        def _parse_key_takeaways(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_takeaways = _parse_key_takeaways(d.pop("keyTakeaways", UNSET))

        def _parse_primary_link_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_link_url = _parse_primary_link_url(d.pop("primaryLinkUrl", UNSET))

        def _parse_primary_link_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_link_label = _parse_primary_link_label(d.pop("primaryLinkLabel", UNSET))

        def _parse_secondary_links(data: object) -> list[ChangelogLink] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                secondary_links_type_0 = []
                _secondary_links_type_0 = data
                for secondary_links_type_0_item_data in _secondary_links_type_0:
                    secondary_links_type_0_item = ChangelogLink.from_dict(secondary_links_type_0_item_data)

                    secondary_links_type_0.append(secondary_links_type_0_item)

                return secondary_links_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChangelogLink] | None | Unset, data)

        secondary_links = _parse_secondary_links(d.pop("secondaryLinks", UNSET))

        def _parse_like_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        like_count = _parse_like_count(d.pop("likeCount", UNSET))

        def _parse_post_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        post_count = _parse_post_count(d.pop("postCount", UNSET))

        def _parse_author(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        author = _parse_author(d.pop("author", UNSET))

        def _parse_views(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        views = _parse_views(d.pop("views", UNSET))

        def _parse_attachment_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attachment_url = _parse_attachment_url(d.pop("attachmentUrl", UNSET))

        def _parse_attachment_youtube_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attachment_youtube_url = _parse_attachment_youtube_url(d.pop("attachmentYoutubeUrl", UNSET))

        _source = d.pop("source", UNSET)
        source: ChangelogSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = ChangelogSource(_source)

        def _parse_post_post_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post_post_id = _parse_post_post_id(d.pop("postPostId", UNSET))

        def _parse_tags(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tags_type_0 = cast(list[str], data)

                return tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))

        changelog_post = cls(
            id=id,
            title=title,
            user_date=user_date,
            created_at=created_at,
            updated_at=updated_at,
            key_takeaways=key_takeaways,
            primary_link_url=primary_link_url,
            primary_link_label=primary_link_label,
            secondary_links=secondary_links,
            like_count=like_count,
            post_count=post_count,
            author=author,
            views=views,
            attachment_url=attachment_url,
            attachment_youtube_url=attachment_youtube_url,
            source=source,
            post_post_id=post_post_id,
            tags=tags,
        )

        return changelog_post
