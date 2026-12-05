from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_api_group_settings_response_account_tenure_requirement import (
    RobloxGroupsApiGroupSettingsResponseAccountTenureRequirement,
)
from ..models.roblox_groups_api_group_settings_response_slowmode import RobloxGroupsApiGroupSettingsResponseSlowmode
from ..models.roblox_groups_api_group_settings_response_verification_level import (
    RobloxGroupsApiGroupSettingsResponseVerificationLevel,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_client_community_tier_info_response import RobloxGroupsClientCommunityTierInfoResponse


T = TypeVar("T", bound="RobloxGroupsApiGroupSettingsResponse")


@_attrs_define
class RobloxGroupsApiGroupSettingsResponse:
    """The settings of a group.

    Attributes:
        is_approval_required (bool | Unset): Whether users need approval to join the group.
        is_builders_club_required (bool | Unset): Deprecated. Builders Club is retired. The value is always false.
        are_enemies_allowed (bool | Unset): Whether the group allows enemy declarations.
        are_group_funds_visible (bool | Unset): Whether the funds of the group are visible to the public.
        are_group_games_visible (bool | Unset): Whether the experiences of the group are visible to the public.
        is_group_name_change_enabled (bool | Unset): Whether the group name can change. The value is always true.
        verification_level (RobloxGroupsApiGroupSettingsResponseVerificationLevel | Unset): The verification level of
            the group: None, Low, Medium, or High. It is null when the value is not available.
        account_tenure_requirement (RobloxGroupsApiGroupSettingsResponseAccountTenureRequirement | Unset): The minimum
            account age that the group requires: None, OneDay, ThreeDays, OneWeek, OneMonth, or ThreeMonths. When the value
            is not available, the field is absent.
        slowmode (RobloxGroupsApiGroupSettingsResponseSlowmode | Unset): The slowmode level of the group, from 0 to 3.
            Slowmode limits how often members can post.
            0 is no slowmode. Levels 1 to 3 are slow, slower, and slowest.
        is_member_list_visible_to_public (bool | Unset): Whether the member list of the group is visible to the public.
        is_auto_assign_role_disabled (bool | Unset): Whether the group does not give its lowest non-guest role to new
            members automatically.
            For newer groups, the value is always true.
            For older groups, the value is the setting of the group.
            When the value is not available, the field is absent.
        has_legacy_auto_assign_role (bool | Unset): Whether the group gives its lowest non-guest role to new members
            automatically.
        community_tier (RobloxGroupsClientCommunityTierInfoResponse | Unset):
    """

    is_approval_required: bool | Unset = UNSET
    is_builders_club_required: bool | Unset = UNSET
    are_enemies_allowed: bool | Unset = UNSET
    are_group_funds_visible: bool | Unset = UNSET
    are_group_games_visible: bool | Unset = UNSET
    is_group_name_change_enabled: bool | Unset = UNSET
    verification_level: RobloxGroupsApiGroupSettingsResponseVerificationLevel | Unset = UNSET
    account_tenure_requirement: RobloxGroupsApiGroupSettingsResponseAccountTenureRequirement | Unset = UNSET
    slowmode: RobloxGroupsApiGroupSettingsResponseSlowmode | Unset = UNSET
    is_member_list_visible_to_public: bool | Unset = UNSET
    is_auto_assign_role_disabled: bool | Unset = UNSET
    has_legacy_auto_assign_role: bool | Unset = UNSET
    community_tier: RobloxGroupsClientCommunityTierInfoResponse | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_approval_required = self.is_approval_required

        is_builders_club_required = self.is_builders_club_required

        are_enemies_allowed = self.are_enemies_allowed

        are_group_funds_visible = self.are_group_funds_visible

        are_group_games_visible = self.are_group_games_visible

        is_group_name_change_enabled = self.is_group_name_change_enabled

        verification_level: str | Unset = UNSET
        if not isinstance(self.verification_level, Unset):
            verification_level = self.verification_level.value

        account_tenure_requirement: str | Unset = UNSET
        if not isinstance(self.account_tenure_requirement, Unset):
            account_tenure_requirement = self.account_tenure_requirement.value

        slowmode: int | Unset = UNSET
        if not isinstance(self.slowmode, Unset):
            slowmode = self.slowmode.value

        is_member_list_visible_to_public = self.is_member_list_visible_to_public

        is_auto_assign_role_disabled = self.is_auto_assign_role_disabled

        has_legacy_auto_assign_role = self.has_legacy_auto_assign_role

        community_tier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.community_tier, Unset):
            community_tier = self.community_tier.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_approval_required is not UNSET:
            field_dict["isApprovalRequired"] = is_approval_required
        if is_builders_club_required is not UNSET:
            field_dict["isBuildersClubRequired"] = is_builders_club_required
        if are_enemies_allowed is not UNSET:
            field_dict["areEnemiesAllowed"] = are_enemies_allowed
        if are_group_funds_visible is not UNSET:
            field_dict["areGroupFundsVisible"] = are_group_funds_visible
        if are_group_games_visible is not UNSET:
            field_dict["areGroupGamesVisible"] = are_group_games_visible
        if is_group_name_change_enabled is not UNSET:
            field_dict["isGroupNameChangeEnabled"] = is_group_name_change_enabled
        if verification_level is not UNSET:
            field_dict["verificationLevel"] = verification_level
        if account_tenure_requirement is not UNSET:
            field_dict["accountTenureRequirement"] = account_tenure_requirement
        if slowmode is not UNSET:
            field_dict["slowmode"] = slowmode
        if is_member_list_visible_to_public is not UNSET:
            field_dict["isMemberListVisibleToPublic"] = is_member_list_visible_to_public
        if is_auto_assign_role_disabled is not UNSET:
            field_dict["isAutoAssignRoleDisabled"] = is_auto_assign_role_disabled
        if has_legacy_auto_assign_role is not UNSET:
            field_dict["hasLegacyAutoAssignRole"] = has_legacy_auto_assign_role
        if community_tier is not UNSET:
            field_dict["communityTier"] = community_tier

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_client_community_tier_info_response import (
            RobloxGroupsClientCommunityTierInfoResponse,  # noqa: PLC0415
        )

        d = dict(src_dict)
        is_approval_required = d.pop("isApprovalRequired", UNSET)

        is_builders_club_required = d.pop("isBuildersClubRequired", UNSET)

        are_enemies_allowed = d.pop("areEnemiesAllowed", UNSET)

        are_group_funds_visible = d.pop("areGroupFundsVisible", UNSET)

        are_group_games_visible = d.pop("areGroupGamesVisible", UNSET)

        is_group_name_change_enabled = d.pop("isGroupNameChangeEnabled", UNSET)

        _verification_level = d.pop("verificationLevel", UNSET)
        verification_level: RobloxGroupsApiGroupSettingsResponseVerificationLevel | Unset
        if isinstance(_verification_level, Unset):
            verification_level = UNSET
        else:
            verification_level = RobloxGroupsApiGroupSettingsResponseVerificationLevel(_verification_level)

        _account_tenure_requirement = d.pop("accountTenureRequirement", UNSET)
        account_tenure_requirement: RobloxGroupsApiGroupSettingsResponseAccountTenureRequirement | Unset
        if isinstance(_account_tenure_requirement, Unset):
            account_tenure_requirement = UNSET
        else:
            account_tenure_requirement = RobloxGroupsApiGroupSettingsResponseAccountTenureRequirement(
                _account_tenure_requirement
            )

        _slowmode = d.pop("slowmode", UNSET)
        slowmode: RobloxGroupsApiGroupSettingsResponseSlowmode | Unset
        if isinstance(_slowmode, Unset):
            slowmode = UNSET
        else:
            slowmode = RobloxGroupsApiGroupSettingsResponseSlowmode(_slowmode)

        is_member_list_visible_to_public = d.pop("isMemberListVisibleToPublic", UNSET)

        is_auto_assign_role_disabled = d.pop("isAutoAssignRoleDisabled", UNSET)

        has_legacy_auto_assign_role = d.pop("hasLegacyAutoAssignRole", UNSET)

        _community_tier = d.pop("communityTier", UNSET)
        community_tier: RobloxGroupsClientCommunityTierInfoResponse | Unset
        if isinstance(_community_tier, Unset):
            community_tier = UNSET
        else:
            community_tier = RobloxGroupsClientCommunityTierInfoResponse.from_dict(_community_tier)

        roblox_groups_api_group_settings_response = cls(
            is_approval_required=is_approval_required,
            is_builders_club_required=is_builders_club_required,
            are_enemies_allowed=are_enemies_allowed,
            are_group_funds_visible=are_group_funds_visible,
            are_group_games_visible=are_group_games_visible,
            is_group_name_change_enabled=is_group_name_change_enabled,
            verification_level=verification_level,
            account_tenure_requirement=account_tenure_requirement,
            slowmode=slowmode,
            is_member_list_visible_to_public=is_member_list_visible_to_public,
            is_auto_assign_role_disabled=is_auto_assign_role_disabled,
            has_legacy_auto_assign_role=has_legacy_auto_assign_role,
            community_tier=community_tier,
        )

        return roblox_groups_api_group_settings_response
