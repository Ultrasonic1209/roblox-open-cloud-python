from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_interactive_element import V2Beta1InteractiveElement
    from ..models.v2_beta_1_rating_descriptor import V2Beta1RatingDescriptor


T = TypeVar("T", bound="V2Beta1Rating")


@_attrs_define
class V2Beta1Rating:
    """
    Attributes:
        rating_authority_id (int | Unset):
        rating_authority_short_text (str | Unset):
        localized_display_text (str | Unset):
        age_rating_id (int | Unset):
        age_rating_short_text (str | Unset):
        age_rating_icon_url (str | Unset):
        numeric_level (int | Unset):
        descriptor_list (list[V2Beta1RatingDescriptor] | Unset):
        locked (bool | Unset):
        interactive_element_list (list[V2Beta1InteractiveElement] | Unset):
        localized_region_text (str | Unset):
    """

    rating_authority_id: int | Unset = UNSET
    rating_authority_short_text: str | Unset = UNSET
    localized_display_text: str | Unset = UNSET
    age_rating_id: int | Unset = UNSET
    age_rating_short_text: str | Unset = UNSET
    age_rating_icon_url: str | Unset = UNSET
    numeric_level: int | Unset = UNSET
    descriptor_list: list[V2Beta1RatingDescriptor] | Unset = UNSET
    locked: bool | Unset = UNSET
    interactive_element_list: list[V2Beta1InteractiveElement] | Unset = UNSET
    localized_region_text: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        rating_authority_id = self.rating_authority_id

        rating_authority_short_text = self.rating_authority_short_text

        localized_display_text = self.localized_display_text

        age_rating_id = self.age_rating_id

        age_rating_short_text = self.age_rating_short_text

        age_rating_icon_url = self.age_rating_icon_url

        numeric_level = self.numeric_level

        descriptor_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.descriptor_list, Unset):
            descriptor_list = []
            for descriptor_list_item_data in self.descriptor_list:
                descriptor_list_item = descriptor_list_item_data.to_dict()
                descriptor_list.append(descriptor_list_item)

        locked = self.locked

        interactive_element_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interactive_element_list, Unset):
            interactive_element_list = []
            for interactive_element_list_item_data in self.interactive_element_list:
                interactive_element_list_item = interactive_element_list_item_data.to_dict()
                interactive_element_list.append(interactive_element_list_item)

        localized_region_text = self.localized_region_text

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if rating_authority_id is not UNSET:
            field_dict["ratingAuthorityID"] = rating_authority_id
        if rating_authority_short_text is not UNSET:
            field_dict["ratingAuthorityShortText"] = rating_authority_short_text
        if localized_display_text is not UNSET:
            field_dict["localizedDisplayText"] = localized_display_text
        if age_rating_id is not UNSET:
            field_dict["ageRatingID"] = age_rating_id
        if age_rating_short_text is not UNSET:
            field_dict["ageRatingShortText"] = age_rating_short_text
        if age_rating_icon_url is not UNSET:
            field_dict["ageRatingIconUrl"] = age_rating_icon_url
        if numeric_level is not UNSET:
            field_dict["numericLevel"] = numeric_level
        if descriptor_list is not UNSET:
            field_dict["descriptorList"] = descriptor_list
        if locked is not UNSET:
            field_dict["locked"] = locked
        if interactive_element_list is not UNSET:
            field_dict["interactiveElementList"] = interactive_element_list
        if localized_region_text is not UNSET:
            field_dict["localizedRegionText"] = localized_region_text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_interactive_element import V2Beta1InteractiveElement  # noqa: PLC0415
        from ..models.v2_beta_1_rating_descriptor import V2Beta1RatingDescriptor  # noqa: PLC0415

        d = dict(src_dict)
        rating_authority_id = d.pop("ratingAuthorityID", UNSET)

        rating_authority_short_text = d.pop("ratingAuthorityShortText", UNSET)

        localized_display_text = d.pop("localizedDisplayText", UNSET)

        age_rating_id = d.pop("ageRatingID", UNSET)

        age_rating_short_text = d.pop("ageRatingShortText", UNSET)

        age_rating_icon_url = d.pop("ageRatingIconUrl", UNSET)

        numeric_level = d.pop("numericLevel", UNSET)

        _descriptor_list = d.pop("descriptorList", UNSET)
        descriptor_list: list[V2Beta1RatingDescriptor] | Unset = UNSET
        if _descriptor_list is not UNSET:
            descriptor_list = []
            for descriptor_list_item_data in _descriptor_list:
                descriptor_list_item = V2Beta1RatingDescriptor.from_dict(descriptor_list_item_data)

                descriptor_list.append(descriptor_list_item)

        locked = d.pop("locked", UNSET)

        _interactive_element_list = d.pop("interactiveElementList", UNSET)
        interactive_element_list: list[V2Beta1InteractiveElement] | Unset = UNSET
        if _interactive_element_list is not UNSET:
            interactive_element_list = []
            for interactive_element_list_item_data in _interactive_element_list:
                interactive_element_list_item = V2Beta1InteractiveElement.from_dict(interactive_element_list_item_data)

                interactive_element_list.append(interactive_element_list_item)

        localized_region_text = d.pop("localizedRegionText", UNSET)

        v2_beta_1_rating = cls(
            rating_authority_id=rating_authority_id,
            rating_authority_short_text=rating_authority_short_text,
            localized_display_text=localized_display_text,
            age_rating_id=age_rating_id,
            age_rating_short_text=age_rating_short_text,
            age_rating_icon_url=age_rating_icon_url,
            numeric_level=numeric_level,
            descriptor_list=descriptor_list,
            locked=locked,
            interactive_element_list=interactive_element_list,
            localized_region_text=localized_region_text,
        )

        return v2_beta_1_rating
