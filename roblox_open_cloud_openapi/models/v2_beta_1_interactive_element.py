from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V2Beta1InteractiveElement")


@_attrs_define
class V2Beta1InteractiveElement:
    """
    Attributes:
        interactive_element_id (str | Unset):
        interactive_element_text (str | Unset):
        localized_display_text (str | Unset):
    """

    interactive_element_id: str | Unset = UNSET
    interactive_element_text: str | Unset = UNSET
    localized_display_text: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        interactive_element_id = self.interactive_element_id

        interactive_element_text = self.interactive_element_text

        localized_display_text = self.localized_display_text

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if interactive_element_id is not UNSET:
            field_dict["interactiveElementID"] = interactive_element_id
        if interactive_element_text is not UNSET:
            field_dict["interactiveElementText"] = interactive_element_text
        if localized_display_text is not UNSET:
            field_dict["localizedDisplayText"] = localized_display_text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        interactive_element_id = d.pop("interactiveElementID", UNSET)

        interactive_element_text = d.pop("interactiveElementText", UNSET)

        localized_display_text = d.pop("localizedDisplayText", UNSET)

        v2_beta_1_interactive_element = cls(
            interactive_element_id=interactive_element_id,
            interactive_element_text=interactive_element_text,
            localized_display_text=localized_display_text,
        )

        return v2_beta_1_interactive_element
