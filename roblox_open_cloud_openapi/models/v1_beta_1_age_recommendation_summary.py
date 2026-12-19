from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v1_beta_1_age_recommendation import V1Beta1AgeRecommendation


T = TypeVar("T", bound="V1Beta1AgeRecommendationSummary")


@_attrs_define
class V1Beta1AgeRecommendationSummary:
    """Age recommendation summary.

    Attributes:
        age_recommendation (V1Beta1AgeRecommendation | Unset): Age recommendation information.
    """

    age_recommendation: V1Beta1AgeRecommendation | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        age_recommendation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.age_recommendation, Unset):
            age_recommendation = self.age_recommendation.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if age_recommendation is not UNSET:
            field_dict["ageRecommendation"] = age_recommendation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v1_beta_1_age_recommendation import V1Beta1AgeRecommendation  # noqa: PLC0415

        d = dict(src_dict)
        _age_recommendation = d.pop("ageRecommendation", UNSET)
        age_recommendation: V1Beta1AgeRecommendation | Unset
        if isinstance(_age_recommendation, Unset):
            age_recommendation = UNSET
        else:
            age_recommendation = V1Beta1AgeRecommendation.from_dict(_age_recommendation)

        v1_beta_1_age_recommendation_summary = cls(
            age_recommendation=age_recommendation,
        )

        return v1_beta_1_age_recommendation_summary
