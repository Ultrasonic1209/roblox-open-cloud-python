from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.experience_review import ExperienceReview


T = TypeVar("T", bound="ExperienceReviewListResponse")


@_attrs_define
class ExperienceReviewListResponse:
    """Response model for experience review lists

    Attributes:
        reviews (list[ExperienceReview]): List of reviews for the current page
        next_cursor (str): The pagination cursor
        has_more (bool): Whether more reviews exist
    """

    reviews: list[ExperienceReview]
    next_cursor: str
    has_more: bool

    def to_dict(self) -> dict[str, Any]:
        reviews = []
        for reviews_item_data in self.reviews:
            reviews_item = reviews_item_data.to_dict()
            reviews.append(reviews_item)

        next_cursor = self.next_cursor

        has_more = self.has_more

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reviews": reviews,
                "next_cursor": next_cursor,
                "has_more": has_more,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experience_review import ExperienceReview  # noqa: PLC0415

        d = dict(src_dict)
        reviews = []
        _reviews = d.pop("reviews")
        for reviews_item_data in _reviews:
            reviews_item = ExperienceReview.from_dict(reviews_item_data)

            reviews.append(reviews_item)

        next_cursor = d.pop("next_cursor")

        has_more = d.pop("has_more")

        experience_review_list_response = cls(
            reviews=reviews,
            next_cursor=next_cursor,
            has_more=has_more,
        )

        return experience_review_list_response
