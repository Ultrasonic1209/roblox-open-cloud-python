from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.affiliate_link import AffiliateLink


T = TypeVar("T", bound="UpdateAffiliateLinkResponse")


@_attrs_define
class UpdateAffiliateLinkResponse:
    """Response for Update Affiliate Link both by user and group.

    Attributes:
        affiliate_link (AffiliateLink): Individual Affiliate link object.
    """

    affiliate_link: AffiliateLink

    def to_dict(self) -> dict[str, Any]:
        affiliate_link = self.affiliate_link.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "affiliateLink": affiliate_link,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.affiliate_link import AffiliateLink  # noqa: PLC0415

        d = dict(src_dict)
        affiliate_link = AffiliateLink.from_dict(d.pop("affiliateLink"))

        update_affiliate_link_response = cls(
            affiliate_link=affiliate_link,
        )

        return update_affiliate_link_response
