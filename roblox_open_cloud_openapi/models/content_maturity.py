from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.content_maturity_enum import ContentMaturityEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContentMaturity")


@_attrs_define
class ContentMaturity:
    """
    Attributes:
        minimum_age (int):
        descriptors (list[str]):
        content_maturity (ContentMaturityEnum):
        is_unrated (bool):
        display_name (None | str | Unset):
    """

    minimum_age: int
    descriptors: list[str]
    content_maturity: ContentMaturityEnum
    is_unrated: bool
    display_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        minimum_age = self.minimum_age

        descriptors = self.descriptors

        content_maturity = self.content_maturity.value

        is_unrated = self.is_unrated

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "minimumAge": minimum_age,
                "descriptors": descriptors,
                "contentMaturity": content_maturity,
                "isUnrated": is_unrated,
            }
        )
        if display_name is not UNSET:
            field_dict["displayName"] = display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        minimum_age = d.pop("minimumAge")

        descriptors = cast(list[str], d.pop("descriptors"))

        content_maturity = ContentMaturityEnum(d.pop("contentMaturity"))

        is_unrated = d.pop("isUnrated")

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        content_maturity = cls(
            minimum_age=minimum_age,
            descriptors=descriptors,
            content_maturity=content_maturity,
            is_unrated=is_unrated,
            display_name=display_name,
        )

        return content_maturity
