from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.experience_quality_insight import ExperienceQualityInsight


T = TypeVar("T", bound="ExperienceQualityEvidence")


@_attrs_define
class ExperienceQualityEvidence:
    """Evidence for experience quality insights.

    Attributes:
        experience_quality_insights (list[ExperienceQualityInsight] | Unset):
    """

    experience_quality_insights: list[ExperienceQualityInsight] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        experience_quality_insights: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.experience_quality_insights, Unset):
            experience_quality_insights = []
            for experience_quality_insights_item_data in self.experience_quality_insights:
                experience_quality_insights_item = experience_quality_insights_item_data.to_dict()
                experience_quality_insights.append(experience_quality_insights_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if experience_quality_insights is not UNSET:
            field_dict["experienceQualityInsights"] = experience_quality_insights

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experience_quality_insight import ExperienceQualityInsight  # noqa: PLC0415

        d = dict(src_dict)
        _experience_quality_insights = d.pop("experienceQualityInsights", UNSET)
        experience_quality_insights: list[ExperienceQualityInsight] | Unset = UNSET
        if _experience_quality_insights is not UNSET:
            experience_quality_insights = []
            for experience_quality_insights_item_data in _experience_quality_insights:
                experience_quality_insights_item = ExperienceQualityInsight.from_dict(
                    experience_quality_insights_item_data
                )

                experience_quality_insights.append(experience_quality_insights_item)

        experience_quality_evidence = cls(
            experience_quality_insights=experience_quality_insights,
        )

        return experience_quality_evidence
