from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.changelog_post import ChangelogPost


T = TypeVar("T", bound="ChangelogPostsResponse")


@_attrs_define
class ChangelogPostsResponse:
    """The paginated changelog feed response.

    Attributes:
        posts (list[ChangelogPost] | None | Unset): Gets or sets the posts.
        page (int | Unset): Gets or sets the page number.
        page_size (int | Unset): Gets or sets the page size.
        total_count (int | Unset): Gets or sets the total matching count.
    """

    posts: list[ChangelogPost] | None | Unset = UNSET
    page: int | Unset = UNSET
    page_size: int | Unset = UNSET
    total_count: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        posts: list[dict[str, Any]] | None | Unset
        if isinstance(self.posts, Unset):
            posts = UNSET
        elif isinstance(self.posts, list):
            posts = []
            for posts_type_0_item_data in self.posts:
                posts_type_0_item = posts_type_0_item_data.to_dict()
                posts.append(posts_type_0_item)

        else:
            posts = self.posts

        page = self.page

        page_size = self.page_size

        total_count = self.total_count

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if posts is not UNSET:
            field_dict["posts"] = posts
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.changelog_post import ChangelogPost  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_posts(data: object) -> list[ChangelogPost] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                posts_type_0 = []
                _posts_type_0 = data
                for posts_type_0_item_data in _posts_type_0:
                    posts_type_0_item = ChangelogPost.from_dict(posts_type_0_item_data)

                    posts_type_0.append(posts_type_0_item)

                return posts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChangelogPost] | None | Unset, data)

        posts = _parse_posts(d.pop("posts", UNSET))

        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total_count = d.pop("totalCount", UNSET)

        changelog_posts_response = cls(
            posts=posts,
            page=page,
            page_size=page_size,
            total_count=total_count,
        )

        return changelog_posts_response
