from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetCreatorMetadataResponse")


@_attrs_define
class GetCreatorMetadataResponse:
    """Response for Get Metadata by user and group.

    Attributes:
        is_eligible_to_create (bool): Whether the user is eligible to create/manage share links via permission model.
        is_allowed_to_create_for_any_experience (bool): Whether the user/group is allowed to create affiliate links
            experiences it doesn't own via Star Code membership.
    """

    is_eligible_to_create: bool
    is_allowed_to_create_for_any_experience: bool

    def to_dict(self) -> dict[str, Any]:
        is_eligible_to_create = self.is_eligible_to_create

        is_allowed_to_create_for_any_experience = self.is_allowed_to_create_for_any_experience

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "isEligibleToCreate": is_eligible_to_create,
                "isAllowedToCreateForAnyExperience": is_allowed_to_create_for_any_experience,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_eligible_to_create = d.pop("isEligibleToCreate")

        is_allowed_to_create_for_any_experience = d.pop("isAllowedToCreateForAnyExperience")

        get_creator_metadata_response = cls(
            is_eligible_to_create=is_eligible_to_create,
            is_allowed_to_create_for_any_experience=is_allowed_to_create_for_any_experience,
        )

        return get_creator_metadata_response
