from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Capabilities")


@_attrs_define
class Capabilities:
    """Represents the user's capabilities within a channel.
    Details their permissions for submitting reviews, category options, and comments.

        Attributes:
            can_submit_review (bool):
            can_submit_category_options (bool | Unset):
            can_submit_comment (bool | Unset):
    """

    can_submit_review: bool
    can_submit_category_options: bool | Unset = UNSET
    can_submit_comment: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        can_submit_review = self.can_submit_review

        can_submit_category_options = self.can_submit_category_options

        can_submit_comment = self.can_submit_comment

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "can_submit_review": can_submit_review,
            }
        )
        if can_submit_category_options is not UNSET:
            field_dict["can_submit_category_options"] = can_submit_category_options
        if can_submit_comment is not UNSET:
            field_dict["can_submit_comment"] = can_submit_comment

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        can_submit_review = d.pop("can_submit_review")

        can_submit_category_options = d.pop("can_submit_category_options", UNSET)

        can_submit_comment = d.pop("can_submit_comment", UNSET)

        capabilities = cls(
            can_submit_review=can_submit_review,
            can_submit_category_options=can_submit_category_options,
            can_submit_comment=can_submit_comment,
        )

        return capabilities
