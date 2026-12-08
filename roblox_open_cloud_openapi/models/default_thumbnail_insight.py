from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DefaultThumbnailInsight")


@_attrs_define
class DefaultThumbnailInsight:
    """Insight for default thumbnail.

    Attributes:
        is_default_thumbnail (bool | Unset):
    """

    is_default_thumbnail: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_default_thumbnail = self.is_default_thumbnail

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_default_thumbnail is not UNSET:
            field_dict["isDefaultThumbnail"] = is_default_thumbnail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_default_thumbnail = d.pop("isDefaultThumbnail", UNSET)

        default_thumbnail_insight = cls(
            is_default_thumbnail=is_default_thumbnail,
        )

        return default_thumbnail_insight
