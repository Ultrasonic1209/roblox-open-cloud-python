from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.feedback_content_type import FeedbackContentType
from ..types import UNSET, Unset

T = TypeVar("T", bound="FeedbackContent")


@_attrs_define
class FeedbackContent:
    """
    Attributes:
        content_type (FeedbackContentType | Unset):
        value (None | str | Unset):
    """

    content_type: FeedbackContentType | Unset = UNSET
    value: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content_type: int | Unset = UNSET
        if not isinstance(self.content_type, Unset):
            content_type = self.content_type.value

        value: None | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if content_type is not UNSET:
            field_dict["contentType"] = content_type
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _content_type = d.pop("contentType", UNSET)
        content_type: FeedbackContentType | Unset
        if isinstance(_content_type, Unset):
            content_type = UNSET
        else:
            content_type = FeedbackContentType(_content_type)

        def _parse_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        feedback_content = cls(
            content_type=content_type,
            value=value,
        )

        return feedback_content
