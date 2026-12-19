from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_age_recommendation import V2Beta1AgeRecommendation


T = TypeVar("T", bound="V2Beta1CreatorOverrides")


@_attrs_define
class V2Beta1CreatorOverrides:
    """This message includes all the related fields overriden by the creator.
    If not null, they will be consolidated with the corresponding fields in AgeRecommendationDetails.

        Attributes:
            creator_overrated_age_recommendation (V2Beta1AgeRecommendation | Unset): Age recommendation information.
            allowed_creator_overrated_age_recommendations (list[V2Beta1AgeRecommendation] | Unset): List of allowed creator
                overrated age recommendations.
    """

    creator_overrated_age_recommendation: V2Beta1AgeRecommendation | Unset = UNSET
    allowed_creator_overrated_age_recommendations: list[V2Beta1AgeRecommendation] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        creator_overrated_age_recommendation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.creator_overrated_age_recommendation, Unset):
            creator_overrated_age_recommendation = self.creator_overrated_age_recommendation.to_dict()

        allowed_creator_overrated_age_recommendations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.allowed_creator_overrated_age_recommendations, Unset):
            allowed_creator_overrated_age_recommendations = []
            for (
                allowed_creator_overrated_age_recommendations_item_data
            ) in self.allowed_creator_overrated_age_recommendations:
                allowed_creator_overrated_age_recommendations_item = (
                    allowed_creator_overrated_age_recommendations_item_data.to_dict()
                )
                allowed_creator_overrated_age_recommendations.append(allowed_creator_overrated_age_recommendations_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if creator_overrated_age_recommendation is not UNSET:
            field_dict["creatorOverratedAgeRecommendation"] = creator_overrated_age_recommendation
        if allowed_creator_overrated_age_recommendations is not UNSET:
            field_dict["allowedCreatorOverratedAgeRecommendations"] = allowed_creator_overrated_age_recommendations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_age_recommendation import V2Beta1AgeRecommendation  # noqa: PLC0415

        d = dict(src_dict)
        _creator_overrated_age_recommendation = d.pop("creatorOverratedAgeRecommendation", UNSET)
        creator_overrated_age_recommendation: V2Beta1AgeRecommendation | Unset
        if isinstance(_creator_overrated_age_recommendation, Unset):
            creator_overrated_age_recommendation = UNSET
        else:
            creator_overrated_age_recommendation = V2Beta1AgeRecommendation.from_dict(
                _creator_overrated_age_recommendation
            )

        _allowed_creator_overrated_age_recommendations = d.pop("allowedCreatorOverratedAgeRecommendations", UNSET)
        allowed_creator_overrated_age_recommendations: list[V2Beta1AgeRecommendation] | Unset = UNSET
        if _allowed_creator_overrated_age_recommendations is not UNSET:
            allowed_creator_overrated_age_recommendations = []
            for (
                allowed_creator_overrated_age_recommendations_item_data
            ) in _allowed_creator_overrated_age_recommendations:
                allowed_creator_overrated_age_recommendations_item = V2Beta1AgeRecommendation.from_dict(
                    allowed_creator_overrated_age_recommendations_item_data
                )

                allowed_creator_overrated_age_recommendations.append(allowed_creator_overrated_age_recommendations_item)

        v2_beta_1_creator_overrides = cls(
            creator_overrated_age_recommendation=creator_overrated_age_recommendation,
            allowed_creator_overrated_age_recommendations=allowed_creator_overrated_age_recommendations,
        )

        return v2_beta_1_creator_overrides
