from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_client_feature_check_status import RobloxGroupsClientFeatureCheckStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsClientFeatureCheck")


@_attrs_define
class RobloxGroupsClientFeatureCheck:
    """
    Attributes:
        name (str | Unset):
        status (RobloxGroupsClientFeatureCheckStatus | Unset):  ['Granted' = 0, 'Denied' = 1, 'Actionable' = 2]
    """

    name: str | Unset = UNSET
    status: RobloxGroupsClientFeatureCheckStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _status = d.pop("status", UNSET)
        status: RobloxGroupsClientFeatureCheckStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = RobloxGroupsClientFeatureCheckStatus(_status)

        roblox_groups_client_feature_check = cls(
            name=name,
            status=status,
        )

        return roblox_groups_client_feature_check
