from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DefaultIconInsight")


@_attrs_define
class DefaultIconInsight:
    """Insight for default icon.

    Attributes:
        is_default_icon (bool | Unset):
    """

    is_default_icon: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_default_icon = self.is_default_icon

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_default_icon is not UNSET:
            field_dict["isDefaultIcon"] = is_default_icon

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_default_icon = d.pop("isDefaultIcon", UNSET)

        default_icon_insight = cls(
            is_default_icon=is_default_icon,
        )

        return default_icon_insight
