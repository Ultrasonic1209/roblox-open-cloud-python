from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RootPlaceDefaultOrEmptyDescriptionInsight")


@_attrs_define
class RootPlaceDefaultOrEmptyDescriptionInsight:
    """Insight for root place default or empty description.

    Attributes:
        is_root_place_default_or_empty_description (bool | Unset):
    """

    is_root_place_default_or_empty_description: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_root_place_default_or_empty_description = self.is_root_place_default_or_empty_description

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_root_place_default_or_empty_description is not UNSET:
            field_dict["isRootPlaceDefaultOrEmptyDescription"] = is_root_place_default_or_empty_description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_root_place_default_or_empty_description = d.pop("isRootPlaceDefaultOrEmptyDescription", UNSET)

        root_place_default_or_empty_description_insight = cls(
            is_root_place_default_or_empty_description=is_root_place_default_or_empty_description,
        )

        return root_place_default_or_empty_description_insight
