from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RootPlaceSimilarToTemplateInsight")


@_attrs_define
class RootPlaceSimilarToTemplateInsight:
    """Insight for root place similar to template.

    Attributes:
        is_root_place_similar_to_template (bool | Unset):
    """

    is_root_place_similar_to_template: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_root_place_similar_to_template = self.is_root_place_similar_to_template

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_root_place_similar_to_template is not UNSET:
            field_dict["isRootPlaceSimilarToTemplate"] = is_root_place_similar_to_template

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_root_place_similar_to_template = d.pop("isRootPlaceSimilarToTemplate", UNSET)

        root_place_similar_to_template_insight = cls(
            is_root_place_similar_to_template=is_root_place_similar_to_template,
        )

        return root_place_similar_to_template_insight
