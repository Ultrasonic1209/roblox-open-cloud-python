from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_models_response_user_model import RobloxGroupsApiModelsResponseUserModel
    from ..models.roblox_groups_api_user_role_response import RobloxGroupsApiUserRoleResponse


T = TypeVar("T", bound="RobloxGroupsApiUserGroupRolesResponse")


@_attrs_define
class RobloxGroupsApiUserGroupRolesResponse:
    """A member of a group and the roles of the member.

    Attributes:
        user (RobloxGroupsApiModelsResponseUserModel | Unset): A Roblox user.
        roles (list[RobloxGroupsApiUserRoleResponse] | Unset): The roles of the member in the group. Private roles are
            returned only when the caller asks for them and can view them.
    """

    user: RobloxGroupsApiModelsResponseUserModel | Unset = UNSET
    roles: list[RobloxGroupsApiUserRoleResponse] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user: dict[str, Any] | Unset = UNSET
        if not isinstance(self.user, Unset):
            user = self.user.to_dict()

        roles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.roles, Unset):
            roles = []
            for roles_item_data in self.roles:
                roles_item = roles_item_data.to_dict()
                roles.append(roles_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if user is not UNSET:
            field_dict["user"] = user
        if roles is not UNSET:
            field_dict["roles"] = roles

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_models_response_user_model import RobloxGroupsApiModelsResponseUserModel  # noqa: PLC0415
        from ..models.roblox_groups_api_user_role_response import RobloxGroupsApiUserRoleResponse  # noqa: PLC0415

        d = dict(src_dict)
        _user = d.pop("user", UNSET)
        user: RobloxGroupsApiModelsResponseUserModel | Unset
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = RobloxGroupsApiModelsResponseUserModel.from_dict(_user)

        _roles = d.pop("roles", UNSET)
        roles: list[RobloxGroupsApiUserRoleResponse] | Unset = UNSET
        if _roles is not UNSET:
            roles = []
            for roles_item_data in _roles:
                roles_item = RobloxGroupsApiUserRoleResponse.from_dict(roles_item_data)

                roles.append(roles_item)

        roblox_groups_api_user_group_roles_response = cls(
            user=user,
            roles=roles,
        )

        return roblox_groups_api_user_group_roles_response
