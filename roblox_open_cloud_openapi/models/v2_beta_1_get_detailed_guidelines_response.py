from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_age_recommendation_details import V2Beta1AgeRecommendationDetails
    from ..models.v2_beta_1_creator_overrides import V2Beta1CreatorOverrides
    from ..models.v2_beta_1_moderation import V2Beta1Moderation
    from ..models.v2_beta_1_restricted_country import V2Beta1RestrictedCountry
    from ..models.v2_beta_1_roblox_product import V2Beta1RobloxProduct


T = TypeVar("T", bound="V2Beta1GetDetailedGuidelinesResponse")


@_attrs_define
class V2Beta1GetDetailedGuidelinesResponse:
    """The detailed guidelines response.

    Attributes:
        age_recommendation_details (V2Beta1AgeRecommendationDetails | Unset): Details on why the age recommendation was
            given.
        restricted_countries (list[V2Beta1RestrictedCountry] | Unset):
        content_language (str | Unset):
        moderation (V2Beta1Moderation | Unset): Moderation information with evaluated usages.
        creator_overrides (V2Beta1CreatorOverrides | Unset): This message includes all the related fields overriden by
            the creator.
            If not null, they will be consolidated with the corresponding fields in AgeRecommendationDetails.
        submit_by (str | Unset):
        roblox_products (list[V2Beta1RobloxProduct] | Unset): Add iarc here
        is_sequestered_for_maturity_questionnaire_violations (bool | Unset): True when the universe is sequestered for
            too many inaccurate maturity questionnaire submissions.
    """

    age_recommendation_details: V2Beta1AgeRecommendationDetails | Unset = UNSET
    restricted_countries: list[V2Beta1RestrictedCountry] | Unset = UNSET
    content_language: str | Unset = UNSET
    moderation: V2Beta1Moderation | Unset = UNSET
    creator_overrides: V2Beta1CreatorOverrides | Unset = UNSET
    submit_by: str | Unset = UNSET
    roblox_products: list[V2Beta1RobloxProduct] | Unset = UNSET
    is_sequestered_for_maturity_questionnaire_violations: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        age_recommendation_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.age_recommendation_details, Unset):
            age_recommendation_details = self.age_recommendation_details.to_dict()

        restricted_countries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.restricted_countries, Unset):
            restricted_countries = []
            for restricted_countries_item_data in self.restricted_countries:
                restricted_countries_item = restricted_countries_item_data.to_dict()
                restricted_countries.append(restricted_countries_item)

        content_language = self.content_language

        moderation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.moderation, Unset):
            moderation = self.moderation.to_dict()

        creator_overrides: dict[str, Any] | Unset = UNSET
        if not isinstance(self.creator_overrides, Unset):
            creator_overrides = self.creator_overrides.to_dict()

        submit_by = self.submit_by

        roblox_products: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.roblox_products, Unset):
            roblox_products = []
            for roblox_products_item_data in self.roblox_products:
                roblox_products_item = roblox_products_item_data.to_dict()
                roblox_products.append(roblox_products_item)

        is_sequestered_for_maturity_questionnaire_violations = self.is_sequestered_for_maturity_questionnaire_violations

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if age_recommendation_details is not UNSET:
            field_dict["ageRecommendationDetails"] = age_recommendation_details
        if restricted_countries is not UNSET:
            field_dict["restrictedCountries"] = restricted_countries
        if content_language is not UNSET:
            field_dict["contentLanguage"] = content_language
        if moderation is not UNSET:
            field_dict["moderation"] = moderation
        if creator_overrides is not UNSET:
            field_dict["creatorOverrides"] = creator_overrides
        if submit_by is not UNSET:
            field_dict["submitBy"] = submit_by
        if roblox_products is not UNSET:
            field_dict["robloxProducts"] = roblox_products
        if is_sequestered_for_maturity_questionnaire_violations is not UNSET:
            field_dict["isSequesteredForMaturityQuestionnaireViolations"] = (
                is_sequestered_for_maturity_questionnaire_violations
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_age_recommendation_details import V2Beta1AgeRecommendationDetails  # noqa: PLC0415
        from ..models.v2_beta_1_creator_overrides import V2Beta1CreatorOverrides  # noqa: PLC0415
        from ..models.v2_beta_1_moderation import V2Beta1Moderation  # noqa: PLC0415
        from ..models.v2_beta_1_restricted_country import V2Beta1RestrictedCountry  # noqa: PLC0415
        from ..models.v2_beta_1_roblox_product import V2Beta1RobloxProduct  # noqa: PLC0415

        d = dict(src_dict)
        _age_recommendation_details = d.pop("ageRecommendationDetails", UNSET)
        age_recommendation_details: V2Beta1AgeRecommendationDetails | Unset
        if isinstance(_age_recommendation_details, Unset):
            age_recommendation_details = UNSET
        else:
            age_recommendation_details = V2Beta1AgeRecommendationDetails.from_dict(_age_recommendation_details)

        _restricted_countries = d.pop("restrictedCountries", UNSET)
        restricted_countries: list[V2Beta1RestrictedCountry] | Unset = UNSET
        if _restricted_countries is not UNSET:
            restricted_countries = []
            for restricted_countries_item_data in _restricted_countries:
                restricted_countries_item = V2Beta1RestrictedCountry.from_dict(restricted_countries_item_data)

                restricted_countries.append(restricted_countries_item)

        content_language = d.pop("contentLanguage", UNSET)

        _moderation = d.pop("moderation", UNSET)
        moderation: V2Beta1Moderation | Unset
        if isinstance(_moderation, Unset):
            moderation = UNSET
        else:
            moderation = V2Beta1Moderation.from_dict(_moderation)

        _creator_overrides = d.pop("creatorOverrides", UNSET)
        creator_overrides: V2Beta1CreatorOverrides | Unset
        if isinstance(_creator_overrides, Unset):
            creator_overrides = UNSET
        else:
            creator_overrides = V2Beta1CreatorOverrides.from_dict(_creator_overrides)

        submit_by = d.pop("submitBy", UNSET)

        _roblox_products = d.pop("robloxProducts", UNSET)
        roblox_products: list[V2Beta1RobloxProduct] | Unset = UNSET
        if _roblox_products is not UNSET:
            roblox_products = []
            for roblox_products_item_data in _roblox_products:
                roblox_products_item = V2Beta1RobloxProduct.from_dict(roblox_products_item_data)

                roblox_products.append(roblox_products_item)

        is_sequestered_for_maturity_questionnaire_violations = d.pop(
            "isSequesteredForMaturityQuestionnaireViolations", UNSET
        )

        v2_beta_1_get_detailed_guidelines_response = cls(
            age_recommendation_details=age_recommendation_details,
            restricted_countries=restricted_countries,
            content_language=content_language,
            moderation=moderation,
            creator_overrides=creator_overrides,
            submit_by=submit_by,
            roblox_products=roblox_products,
            is_sequestered_for_maturity_questionnaire_violations=is_sequestered_for_maturity_questionnaire_violations,
        )

        return v2_beta_1_get_detailed_guidelines_response
