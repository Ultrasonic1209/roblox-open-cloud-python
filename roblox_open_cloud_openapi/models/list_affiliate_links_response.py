from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.affiliate_link import AffiliateLink


T = TypeVar("T", bound="ListAffiliateLinksResponse")


@_attrs_define
class ListAffiliateLinksResponse:
    """Response for List All Affiliate Links

    Attributes:
        affiliate_links (list[AffiliateLink]): All the affiliate links owned by the creator / group
        total_count (int): Total number of Affiliate links
        next_page_token (None | str | Unset): Next page token for pagination.
    """

    affiliate_links: list[AffiliateLink]
    total_count: int
    next_page_token: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        affiliate_links = []
        for affiliate_links_item_data in self.affiliate_links:
            affiliate_links_item = affiliate_links_item_data.to_dict()
            affiliate_links.append(affiliate_links_item)

        total_count = self.total_count

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "affiliateLinks": affiliate_links,
                "totalCount": total_count,
            }
        )
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.affiliate_link import AffiliateLink  # noqa: PLC0415

        d = dict(src_dict)
        affiliate_links = []
        _affiliate_links = d.pop("affiliateLinks")
        for affiliate_links_item_data in _affiliate_links:
            affiliate_links_item = AffiliateLink.from_dict(affiliate_links_item_data)

            affiliate_links.append(affiliate_links_item)

        total_count = d.pop("totalCount")

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        list_affiliate_links_response = cls(
            affiliate_links=affiliate_links,
            total_count=total_count,
            next_page_token=next_page_token,
        )

        return list_affiliate_links_response
