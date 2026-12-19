from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="V1Beta1SaveCreatorControlsAgeRestrictionResponse")


@_attrs_define
class V1Beta1SaveCreatorControlsAgeRestrictionResponse:
    """The response to save the age restriction for creator controls."""

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        v1_beta_1_save_creator_controls_age_restriction_response = cls()

        return v1_beta_1_save_creator_controls_age_restriction_response
