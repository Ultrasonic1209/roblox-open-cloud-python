from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="V2Beta1RatingDescriptor")


@_attrs_define
class V2Beta1RatingDescriptor:
    """
    Attributes:
        descriptor_id (int | Unset):
        descriptor_text (str | Unset):
        localized_display_text (str | Unset):
    """

    descriptor_id: int | Unset = UNSET
    descriptor_text: str | Unset = UNSET
    localized_display_text: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        descriptor_id = self.descriptor_id

        descriptor_text = self.descriptor_text

        localized_display_text = self.localized_display_text

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if descriptor_id is not UNSET:
            field_dict["descriptorID"] = descriptor_id
        if descriptor_text is not UNSET:
            field_dict["descriptorText"] = descriptor_text
        if localized_display_text is not UNSET:
            field_dict["localizedDisplayText"] = localized_display_text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        descriptor_id = d.pop("descriptorID", UNSET)

        descriptor_text = d.pop("descriptorText", UNSET)

        localized_display_text = d.pop("localizedDisplayText", UNSET)

        v2_beta_1_rating_descriptor = cls(
            descriptor_id=descriptor_id,
            descriptor_text=descriptor_text,
            localized_display_text=localized_display_text,
        )

        return v2_beta_1_rating_descriptor
