from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_descriptor_label import V2Beta1DescriptorLabel
    from ..models.v2_beta_1_interactive_element import V2Beta1InteractiveElement
    from ..models.v2_beta_1_rating import V2Beta1Rating


T = TypeVar("T", bound="V2Beta1IarcProduct")


@_attrs_define
class V2Beta1IarcProduct:
    """
    Attributes:
        interactive_element_list (list[V2Beta1InteractiveElement] | Unset):
        rating_list (list[V2Beta1Rating] | Unset):
        rating_logic_version (str | Unset):
        orc_version (str | Unset):
        descriptors (list[V2Beta1DescriptorLabel] | Unset):
    """

    interactive_element_list: list[V2Beta1InteractiveElement] | Unset = UNSET
    rating_list: list[V2Beta1Rating] | Unset = UNSET
    rating_logic_version: str | Unset = UNSET
    orc_version: str | Unset = UNSET
    descriptors: list[V2Beta1DescriptorLabel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        interactive_element_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.interactive_element_list, Unset):
            interactive_element_list = []
            for interactive_element_list_item_data in self.interactive_element_list:
                interactive_element_list_item = interactive_element_list_item_data.to_dict()
                interactive_element_list.append(interactive_element_list_item)

        rating_list: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rating_list, Unset):
            rating_list = []
            for rating_list_item_data in self.rating_list:
                rating_list_item = rating_list_item_data.to_dict()
                rating_list.append(rating_list_item)

        rating_logic_version = self.rating_logic_version

        orc_version = self.orc_version

        descriptors: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.descriptors, Unset):
            descriptors = []
            for descriptors_item_data in self.descriptors:
                descriptors_item = descriptors_item_data.to_dict()
                descriptors.append(descriptors_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if interactive_element_list is not UNSET:
            field_dict["interactiveElementList"] = interactive_element_list
        if rating_list is not UNSET:
            field_dict["ratingList"] = rating_list
        if rating_logic_version is not UNSET:
            field_dict["ratingLogicVersion"] = rating_logic_version
        if orc_version is not UNSET:
            field_dict["orcVersion"] = orc_version
        if descriptors is not UNSET:
            field_dict["descriptors"] = descriptors

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_descriptor_label import V2Beta1DescriptorLabel  # noqa: PLC0415
        from ..models.v2_beta_1_interactive_element import V2Beta1InteractiveElement  # noqa: PLC0415
        from ..models.v2_beta_1_rating import V2Beta1Rating  # noqa: PLC0415

        d = dict(src_dict)
        _interactive_element_list = d.pop("interactiveElementList", UNSET)
        interactive_element_list: list[V2Beta1InteractiveElement] | Unset = UNSET
        if _interactive_element_list is not UNSET:
            interactive_element_list = []
            for interactive_element_list_item_data in _interactive_element_list:
                interactive_element_list_item = V2Beta1InteractiveElement.from_dict(interactive_element_list_item_data)

                interactive_element_list.append(interactive_element_list_item)

        _rating_list = d.pop("ratingList", UNSET)
        rating_list: list[V2Beta1Rating] | Unset = UNSET
        if _rating_list is not UNSET:
            rating_list = []
            for rating_list_item_data in _rating_list:
                rating_list_item = V2Beta1Rating.from_dict(rating_list_item_data)

                rating_list.append(rating_list_item)

        rating_logic_version = d.pop("ratingLogicVersion", UNSET)

        orc_version = d.pop("orcVersion", UNSET)

        _descriptors = d.pop("descriptors", UNSET)
        descriptors: list[V2Beta1DescriptorLabel] | Unset = UNSET
        if _descriptors is not UNSET:
            descriptors = []
            for descriptors_item_data in _descriptors:
                descriptors_item = V2Beta1DescriptorLabel.from_dict(descriptors_item_data)

                descriptors.append(descriptors_item)

        v2_beta_1_iarc_product = cls(
            interactive_element_list=interactive_element_list,
            rating_list=rating_list,
            rating_logic_version=rating_logic_version,
            orc_version=orc_version,
            descriptors=descriptors,
        )

        return v2_beta_1_iarc_product
