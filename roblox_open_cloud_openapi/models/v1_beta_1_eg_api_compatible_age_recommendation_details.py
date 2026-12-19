from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v1_beta_1_age_recommendation_summary import V1Beta1AgeRecommendationSummary
    from ..models.v1_beta_1_eg_api_compatible_experience_descriptor_usage import (
        V1Beta1EgApiCompatibleExperienceDescriptorUsage,
    )


T = TypeVar("T", bound="V1Beta1EgApiCompatibleAgeRecommendationDetails")


@_attrs_define
class V1Beta1EgApiCompatibleAgeRecommendationDetails:
    """FE compatible version of AgeRecommendationDetails.

    Attributes:
        summary (V1Beta1AgeRecommendationSummary | Unset): Age recommendation summary.
        descriptor_usages (list[V1Beta1EgApiCompatibleExperienceDescriptorUsage] | Unset):
    """

    summary: V1Beta1AgeRecommendationSummary | Unset = UNSET
    descriptor_usages: list[V1Beta1EgApiCompatibleExperienceDescriptorUsage] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        descriptor_usages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.descriptor_usages, Unset):
            descriptor_usages = []
            for descriptor_usages_item_data in self.descriptor_usages:
                descriptor_usages_item = descriptor_usages_item_data.to_dict()
                descriptor_usages.append(descriptor_usages_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if summary is not UNSET:
            field_dict["summary"] = summary
        if descriptor_usages is not UNSET:
            field_dict["descriptorUsages"] = descriptor_usages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v1_beta_1_age_recommendation_summary import V1Beta1AgeRecommendationSummary  # noqa: PLC0415
        from ..models.v1_beta_1_eg_api_compatible_experience_descriptor_usage import (
            V1Beta1EgApiCompatibleExperienceDescriptorUsage,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: V1Beta1AgeRecommendationSummary | Unset
        if isinstance(_summary, Unset):
            summary = UNSET
        else:
            summary = V1Beta1AgeRecommendationSummary.from_dict(_summary)

        _descriptor_usages = d.pop("descriptorUsages", UNSET)
        descriptor_usages: list[V1Beta1EgApiCompatibleExperienceDescriptorUsage] | Unset = UNSET
        if _descriptor_usages is not UNSET:
            descriptor_usages = []
            for descriptor_usages_item_data in _descriptor_usages:
                descriptor_usages_item = V1Beta1EgApiCompatibleExperienceDescriptorUsage.from_dict(
                    descriptor_usages_item_data
                )

                descriptor_usages.append(descriptor_usages_item)

        v1_beta_1_eg_api_compatible_age_recommendation_details = cls(
            summary=summary,
            descriptor_usages=descriptor_usages,
        )

        return v1_beta_1_eg_api_compatible_age_recommendation_details
