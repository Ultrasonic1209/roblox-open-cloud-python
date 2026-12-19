from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v1_beta_1_eg_api_compatible_age_recommendation_details import (
        V1Beta1EgApiCompatibleAgeRecommendationDetails,
    )


T = TypeVar("T", bound="V1Beta1GetAgeRecommendationResponse")


@_attrs_define
class V1Beta1GetAgeRecommendationResponse:
    """Age recommendation response for EG API format

    Attributes:
        age_recommendation_details (V1Beta1EgApiCompatibleAgeRecommendationDetails | Unset): FE compatible version of
            AgeRecommendationDetails.
        content_language (str | Unset):
        header_display_name (str | Unset): Localized "Content Maturity" to qualify maturity values such as "Mild".
        header_display_name_short (str | Unset): Shorter version of header_display_name for smaller screen, e.g. mobile.
    """

    age_recommendation_details: V1Beta1EgApiCompatibleAgeRecommendationDetails | Unset = UNSET
    content_language: str | Unset = UNSET
    header_display_name: str | Unset = UNSET
    header_display_name_short: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        age_recommendation_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.age_recommendation_details, Unset):
            age_recommendation_details = self.age_recommendation_details.to_dict()

        content_language = self.content_language

        header_display_name = self.header_display_name

        header_display_name_short = self.header_display_name_short

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if age_recommendation_details is not UNSET:
            field_dict["ageRecommendationDetails"] = age_recommendation_details
        if content_language is not UNSET:
            field_dict["contentLanguage"] = content_language
        if header_display_name is not UNSET:
            field_dict["headerDisplayName"] = header_display_name
        if header_display_name_short is not UNSET:
            field_dict["headerDisplayNameShort"] = header_display_name_short

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v1_beta_1_eg_api_compatible_age_recommendation_details import (
            V1Beta1EgApiCompatibleAgeRecommendationDetails,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _age_recommendation_details = d.pop("ageRecommendationDetails", UNSET)
        age_recommendation_details: V1Beta1EgApiCompatibleAgeRecommendationDetails | Unset
        if isinstance(_age_recommendation_details, Unset):
            age_recommendation_details = UNSET
        else:
            age_recommendation_details = V1Beta1EgApiCompatibleAgeRecommendationDetails.from_dict(
                _age_recommendation_details
            )

        content_language = d.pop("contentLanguage", UNSET)

        header_display_name = d.pop("headerDisplayName", UNSET)

        header_display_name_short = d.pop("headerDisplayNameShort", UNSET)

        v1_beta_1_get_age_recommendation_response = cls(
            age_recommendation_details=age_recommendation_details,
            content_language=content_language,
            header_display_name=header_display_name,
            header_display_name_short=header_display_name_short,
        )

        return v1_beta_1_get_age_recommendation_response
