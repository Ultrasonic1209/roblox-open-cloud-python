from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UniverseQualityStatusResponse")


@_attrs_define
class UniverseQualityStatusResponse:
    """
    Attributes:
        universe_id (int | Unset):
        is_content_quality_compliant (bool | Unset):
    """

    universe_id: int | Unset = UNSET
    is_content_quality_compliant: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        is_content_quality_compliant = self.is_content_quality_compliant

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if is_content_quality_compliant is not UNSET:
            field_dict["isContentQualityCompliant"] = is_content_quality_compliant

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        is_content_quality_compliant = d.pop("isContentQualityCompliant", UNSET)

        universe_quality_status_response = cls(
            universe_id=universe_id,
            is_content_quality_compliant=is_content_quality_compliant,
        )

        return universe_quality_status_response
