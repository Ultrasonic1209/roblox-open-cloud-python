from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.review_category_type import ReviewCategoryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateReviewRequest")


@_attrs_define
class CreateReviewRequest:
    """Represents request model for create review endpoint

    Attributes:
        comment (None | str | Unset): Review comment text
        category_type (ReviewCategoryType | Unset):
        category_option_ids (list[str] | None | Unset): List of category option IDs
    """

    comment: None | str | Unset = UNSET
    category_type: ReviewCategoryType | Unset = UNSET
    category_option_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        category_type: str | Unset = UNSET
        if not isinstance(self.category_type, Unset):
            category_type = self.category_type.value

        category_option_ids: list[str] | None | Unset
        if isinstance(self.category_option_ids, Unset):
            category_option_ids = UNSET
        elif isinstance(self.category_option_ids, list):
            category_option_ids = self.category_option_ids

        else:
            category_option_ids = self.category_option_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if comment is not UNSET:
            field_dict["comment"] = comment
        if category_type is not UNSET:
            field_dict["category_type"] = category_type
        if category_option_ids is not UNSET:
            field_dict["category_option_ids"] = category_option_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))

        _category_type = d.pop("category_type", UNSET)
        category_type: ReviewCategoryType | Unset
        if isinstance(_category_type, Unset):
            category_type = UNSET
        else:
            category_type = ReviewCategoryType(_category_type)

        def _parse_category_option_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                category_option_ids_type_0 = cast(list[str], data)

                return category_option_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        category_option_ids = _parse_category_option_ids(d.pop("category_option_ids", UNSET))

        create_review_request = cls(
            comment=comment,
            category_type=category_type,
            category_option_ids=category_option_ids,
        )

        return create_review_request
