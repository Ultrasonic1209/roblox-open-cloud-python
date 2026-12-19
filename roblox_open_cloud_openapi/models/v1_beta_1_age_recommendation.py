from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.v1_beta_1igrs_rating import V1Beta1IGRSRating
from ..types import UNSET, Unset

T = TypeVar("T", bound="V1Beta1AgeRecommendation")


@_attrs_define
class V1Beta1AgeRecommendation:
    """Age recommendation information.

    Attributes:
        display_name (str | Unset): This is the age recommendation display name, currently serving the content maturity
            label, e.g. "Restricted" or "Moderate".
        minimum_age (int | Unset):
        display_name_with_header_short (str | Unset): Showing just display name such as "Mild" can be confusing in some
            UI surfacaes.
            Use this display name that qualifies the value with "Maturity".
            The end result is localized "Maturity: Mild" or "Mild, Maturity" in some languages.
            This result helps clarify on some platforms and screens that these are our maturity restrictions.
        minimum_age_display (str | Unset): This just shows the display string for the minimum age, e.g. "13+" or "All"
            This is used to show the minimum age string to users to help communicate restrictions accurately.
        content_maturity (str | Unset): Explicit maturity of the content, defaults to "unrated" if not available
        igrs_rating (V1Beta1IGRSRating | Unset): IGRS rating enum for Indonesia Game Rating System classifications.
        igrs_rating_display_message (str | Unset): Display message for the IGRS rating.
    """

    display_name: str | Unset = UNSET
    minimum_age: int | Unset = UNSET
    display_name_with_header_short: str | Unset = UNSET
    minimum_age_display: str | Unset = UNSET
    content_maturity: str | Unset = UNSET
    igrs_rating: V1Beta1IGRSRating | Unset = UNSET
    igrs_rating_display_message: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        minimum_age = self.minimum_age

        display_name_with_header_short = self.display_name_with_header_short

        minimum_age_display = self.minimum_age_display

        content_maturity = self.content_maturity

        igrs_rating: str | Unset = UNSET
        if not isinstance(self.igrs_rating, Unset):
            igrs_rating = self.igrs_rating.value

        igrs_rating_display_message = self.igrs_rating_display_message

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if minimum_age is not UNSET:
            field_dict["minimumAge"] = minimum_age
        if display_name_with_header_short is not UNSET:
            field_dict["displayNameWithHeaderShort"] = display_name_with_header_short
        if minimum_age_display is not UNSET:
            field_dict["minimumAgeDisplay"] = minimum_age_display
        if content_maturity is not UNSET:
            field_dict["contentMaturity"] = content_maturity
        if igrs_rating is not UNSET:
            field_dict["igrsRating"] = igrs_rating
        if igrs_rating_display_message is not UNSET:
            field_dict["igrsRatingDisplayMessage"] = igrs_rating_display_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_name = d.pop("displayName", UNSET)

        minimum_age = d.pop("minimumAge", UNSET)

        display_name_with_header_short = d.pop("displayNameWithHeaderShort", UNSET)

        minimum_age_display = d.pop("minimumAgeDisplay", UNSET)

        content_maturity = d.pop("contentMaturity", UNSET)

        _igrs_rating = d.pop("igrsRating", UNSET)
        igrs_rating: V1Beta1IGRSRating | Unset
        if isinstance(_igrs_rating, Unset):
            igrs_rating = UNSET
        else:
            igrs_rating = V1Beta1IGRSRating(_igrs_rating)

        igrs_rating_display_message = d.pop("igrsRatingDisplayMessage", UNSET)

        v1_beta_1_age_recommendation = cls(
            display_name=display_name,
            minimum_age=minimum_age,
            display_name_with_header_short=display_name_with_header_short,
            minimum_age_display=minimum_age_display,
            content_maturity=content_maturity,
            igrs_rating=igrs_rating,
            igrs_rating_display_message=igrs_rating_display_message,
        )

        return v1_beta_1_age_recommendation
