from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_age_recommendation_summary import V2Beta1AgeRecommendationSummary
    from ..models.v2_beta_1_experience_descriptor_usages import V2Beta1ExperienceDescriptorUsages


T = TypeVar("T", bound="V2Beta1AgeRecommendationDetails")


@_attrs_define
class V2Beta1AgeRecommendationDetails:
    """Details on why the age recommendation was given.

    Attributes:
        age_recommendation_summary (V2Beta1AgeRecommendationSummary | Unset): Age recommendation summary.
        experience_descriptor_usages (V2Beta1ExperienceDescriptorUsages | Unset): A collection of
            ExperienceDescriptorUsages.
    """

    age_recommendation_summary: V2Beta1AgeRecommendationSummary | Unset = UNSET
    experience_descriptor_usages: V2Beta1ExperienceDescriptorUsages | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        age_recommendation_summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.age_recommendation_summary, Unset):
            age_recommendation_summary = self.age_recommendation_summary.to_dict()

        experience_descriptor_usages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.experience_descriptor_usages, Unset):
            experience_descriptor_usages = self.experience_descriptor_usages.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if age_recommendation_summary is not UNSET:
            field_dict["ageRecommendationSummary"] = age_recommendation_summary
        if experience_descriptor_usages is not UNSET:
            field_dict["experienceDescriptorUsages"] = experience_descriptor_usages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_age_recommendation_summary import V2Beta1AgeRecommendationSummary  # noqa: PLC0415
        from ..models.v2_beta_1_experience_descriptor_usages import V2Beta1ExperienceDescriptorUsages  # noqa: PLC0415

        d = dict(src_dict)
        _age_recommendation_summary = d.pop("ageRecommendationSummary", UNSET)
        age_recommendation_summary: V2Beta1AgeRecommendationSummary | Unset
        if isinstance(_age_recommendation_summary, Unset):
            age_recommendation_summary = UNSET
        else:
            age_recommendation_summary = V2Beta1AgeRecommendationSummary.from_dict(_age_recommendation_summary)

        _experience_descriptor_usages = d.pop("experienceDescriptorUsages", UNSET)
        experience_descriptor_usages: V2Beta1ExperienceDescriptorUsages | Unset
        if isinstance(_experience_descriptor_usages, Unset):
            experience_descriptor_usages = UNSET
        else:
            experience_descriptor_usages = V2Beta1ExperienceDescriptorUsages.from_dict(_experience_descriptor_usages)

        v2_beta_1_age_recommendation_details = cls(
            age_recommendation_summary=age_recommendation_summary,
            experience_descriptor_usages=experience_descriptor_usages,
        )

        return v2_beta_1_age_recommendation_details
