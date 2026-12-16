from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_open_cloud_cloud_v2_user_restriction_log import RobloxOpenCloudCloudV2UserRestrictionLog


T = TypeVar("T", bound="RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse")


@_attrs_define
class RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse:
    """Returns a list of change logs applied to UserRestriction resources.

    Attributes:
        logs (list[RobloxOpenCloudCloudV2UserRestrictionLog] | Unset): The UserRestrictionLogs from the specified
            Universe.
        next_page_token (str | Unset): A token that you can send as a `pageToken` parameter to retrieve the next
            page. If this field is omitted, there are no subsequent pages.
    """

    logs: list[RobloxOpenCloudCloudV2UserRestrictionLog] | Unset = UNSET
    next_page_token: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        logs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.logs, Unset):
            logs = []
            for logs_item_data in self.logs:
                logs_item = logs_item_data.to_dict()
                logs.append(logs_item)

        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if logs is not UNSET:
            field_dict["logs"] = logs
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_open_cloud_cloud_v2_user_restriction_log import RobloxOpenCloudCloudV2UserRestrictionLog  # noqa: PLC0415

        d = dict(src_dict)
        _logs = d.pop("logs", UNSET)
        logs: list[RobloxOpenCloudCloudV2UserRestrictionLog] | Unset = UNSET
        if _logs is not UNSET:
            logs = []
            for logs_item_data in _logs:
                logs_item = RobloxOpenCloudCloudV2UserRestrictionLog.from_dict(logs_item_data)

                logs.append(logs_item)

        next_page_token = d.pop("nextPageToken", UNSET)

        roblox_open_cloud_cloud_v2_list_user_restriction_logs_response = cls(
            logs=logs,
            next_page_token=next_page_token,
        )

        return roblox_open_cloud_cloud_v2_list_user_restriction_logs_response
