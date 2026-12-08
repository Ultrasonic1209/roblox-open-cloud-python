from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RootPlaceDefaultNameInsight")


@_attrs_define
class RootPlaceDefaultNameInsight:
    """Insight for root place default name.

    Attributes:
        is_root_place_default_name (bool | Unset):
    """

    is_root_place_default_name: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_root_place_default_name = self.is_root_place_default_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_root_place_default_name is not UNSET:
            field_dict["isRootPlaceDefaultName"] = is_root_place_default_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_root_place_default_name = d.pop("isRootPlaceDefaultName", UNSET)

        root_place_default_name_insight = cls(
            is_root_place_default_name=is_root_place_default_name,
        )

        return root_place_default_name_insight
