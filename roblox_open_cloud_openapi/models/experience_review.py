from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.experience_review_metadata import ExperienceReviewMetadata


T = TypeVar("T", bound="ExperienceReview")


@_attrs_define
class ExperienceReview:
    """Response model for experience review

    Attributes:
        id (str): ID of the review
        asset_id (int): The asset id the review is for
        asset_version (int): The asset version the review is for
        comment (str): The text of the comment
        category_type (str): Category type of the comment
        category_option_ids (list[str]): List of category options of the comment
        metadata (ExperienceReviewMetadata): Response model for experience review metadata
        created_utc (int): The time the comment was created in UTC
    """

    id: str
    asset_id: int
    asset_version: int
    comment: str
    category_type: str
    category_option_ids: list[str]
    metadata: ExperienceReviewMetadata
    created_utc: int

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        asset_id = self.asset_id

        asset_version = self.asset_version

        comment = self.comment

        category_type = self.category_type

        category_option_ids = self.category_option_ids

        metadata = self.metadata.to_dict()

        created_utc = self.created_utc

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "asset_id": asset_id,
                "asset_version": asset_version,
                "comment": comment,
                "category_type": category_type,
                "category_option_ids": category_option_ids,
                "metadata": metadata,
                "created_utc": created_utc,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experience_review_metadata import ExperienceReviewMetadata  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        asset_id = d.pop("asset_id")

        asset_version = d.pop("asset_version")

        comment = d.pop("comment")

        category_type = d.pop("category_type")

        category_option_ids = cast(list[str], d.pop("category_option_ids"))

        metadata = ExperienceReviewMetadata.from_dict(d.pop("metadata"))

        created_utc = d.pop("created_utc")

        experience_review = cls(
            id=id,
            asset_id=asset_id,
            asset_version=asset_version,
            comment=comment,
            category_type=category_type,
            category_option_ids=category_option_ids,
            metadata=metadata,
            created_utc=created_utc,
        )

        return experience_review
