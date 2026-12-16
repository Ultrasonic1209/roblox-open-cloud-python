from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionTypeTypesGameJoinRestriction")


@_attrs_define
class RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionTypeTypesGameJoinRestriction:
    """Represents game join restriction."""

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        roblox_open_cloud_cloud_v2_user_restriction_log_types_restriction_type_types_game_join_restriction = cls()

        return roblox_open_cloud_cloud_v2_user_restriction_log_types_restriction_type_types_game_join_restriction
