from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_models_response_resolved_permissions_for_entity_page_item_response_permissions import (
        RobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponsePermissions,
    )


T = TypeVar("T", bound="RobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse")


@_attrs_define
class RobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse:
    """An entity of a group and the permissions that the caller has on it.

    Attributes:
        entity_id (str | Unset): The ID of the entity. For roles, it is the ID of the role.
        permissions (RobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponsePermissions | Unset): The
            permissions of the caller on the entity. Each key is the internal name of a permission. Each value is true when
            the caller has the permission. Otherwise it is false.
            The set of keys can grow over time.
    """

    entity_id: str | Unset = UNSET
    permissions: RobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponsePermissions | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        entity_id = self.entity_id

        permissions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if entity_id is not UNSET:
            field_dict["entityId"] = entity_id
        if permissions is not UNSET:
            field_dict["permissions"] = permissions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_models_response_resolved_permissions_for_entity_page_item_response_permissions import (
            RobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponsePermissions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        entity_id = d.pop("entityId", UNSET)

        _permissions = d.pop("permissions", UNSET)
        permissions: RobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponsePermissions | Unset
        if isinstance(_permissions, Unset):
            permissions = UNSET
        else:
            permissions = (
                RobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponsePermissions.from_dict(
                    _permissions
                )
            )

        roblox_groups_api_models_response_resolved_permissions_for_entity_page_item_response = cls(
            entity_id=entity_id,
            permissions=permissions,
        )

        return roblox_groups_api_models_response_resolved_permissions_for_entity_page_item_response
