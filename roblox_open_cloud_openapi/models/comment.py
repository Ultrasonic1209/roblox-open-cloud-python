from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Comment")


@_attrs_define
class Comment:
    """Represents configuration for the comment input field in the review form.
    Includes detail likes the label, placeholder text, and character length restrictions.

        Attributes:
            label (None | str | Unset):
            placeholder_text (None | str | Unset):
            minimum_length (int | None | Unset):
            maximum_length (int | None | Unset):
    """

    label: None | str | Unset = UNSET
    placeholder_text: None | str | Unset = UNSET
    minimum_length: int | None | Unset = UNSET
    maximum_length: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        placeholder_text: None | str | Unset
        if isinstance(self.placeholder_text, Unset):
            placeholder_text = UNSET
        else:
            placeholder_text = self.placeholder_text

        minimum_length: int | None | Unset
        if isinstance(self.minimum_length, Unset):
            minimum_length = UNSET
        else:
            minimum_length = self.minimum_length

        maximum_length: int | None | Unset
        if isinstance(self.maximum_length, Unset):
            maximum_length = UNSET
        else:
            maximum_length = self.maximum_length

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if label is not UNSET:
            field_dict["label"] = label
        if placeholder_text is not UNSET:
            field_dict["placeholder_text"] = placeholder_text
        if minimum_length is not UNSET:
            field_dict["minimum_length"] = minimum_length
        if maximum_length is not UNSET:
            field_dict["maximum_length"] = maximum_length

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_placeholder_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        placeholder_text = _parse_placeholder_text(d.pop("placeholder_text", UNSET))

        def _parse_minimum_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        minimum_length = _parse_minimum_length(d.pop("minimum_length", UNSET))

        def _parse_maximum_length(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        maximum_length = _parse_maximum_length(d.pop("maximum_length", UNSET))

        comment = cls(
            label=label,
            placeholder_text=placeholder_text,
            minimum_length=minimum_length,
            maximum_length=maximum_length,
        )

        return comment
