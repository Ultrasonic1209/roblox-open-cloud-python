from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.mixed_content_feed_item import MixedContentFeedItem
    from ..models.pagination_meta import PaginationMeta


T = TypeVar("T", bound="GetFeedsResponse")


@_attrs_define
class GetFeedsResponse:
    """
    Attributes:
        feed_items (list[MixedContentFeedItem] | None | Unset):
        meta (None | PaginationMeta | Unset):
    """

    feed_items: list[MixedContentFeedItem] | None | Unset = UNSET
    meta: None | PaginationMeta | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.pagination_meta import PaginationMeta  # noqa: PLC0415

        feed_items: list[dict[str, Any]] | None | Unset
        if isinstance(self.feed_items, Unset):
            feed_items = UNSET
        elif isinstance(self.feed_items, list):
            feed_items = []
            for feed_items_type_0_item_data in self.feed_items:
                feed_items_type_0_item = feed_items_type_0_item_data.to_dict()
                feed_items.append(feed_items_type_0_item)

        else:
            feed_items = self.feed_items

        meta: dict[str, Any] | None | Unset
        if isinstance(self.meta, Unset):
            meta = UNSET
        elif isinstance(self.meta, PaginationMeta):
            meta = self.meta.to_dict()
        else:
            meta = self.meta

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if feed_items is not UNSET:
            field_dict["feedItems"] = feed_items
        if meta is not UNSET:
            field_dict["meta"] = meta

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.mixed_content_feed_item import MixedContentFeedItem  # noqa: PLC0415
        from ..models.pagination_meta import PaginationMeta  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_feed_items(data: object) -> list[MixedContentFeedItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                feed_items_type_0 = []
                _feed_items_type_0 = data
                for feed_items_type_0_item_data in _feed_items_type_0:
                    feed_items_type_0_item = MixedContentFeedItem.from_dict(feed_items_type_0_item_data)

                    feed_items_type_0.append(feed_items_type_0_item)

                return feed_items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MixedContentFeedItem] | None | Unset, data)

        feed_items = _parse_feed_items(d.pop("feedItems", UNSET))

        def _parse_meta(data: object) -> None | PaginationMeta | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                meta_type_1 = PaginationMeta.from_dict(data)

                return meta_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PaginationMeta | Unset, data)

        meta = _parse_meta(d.pop("meta", UNSET))

        get_feeds_response = cls(
            feed_items=feed_items,
            meta=meta,
        )

        return get_feeds_response
