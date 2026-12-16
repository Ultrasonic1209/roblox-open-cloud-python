from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ScheduledNotificationJoinExperience")


@_attrs_define
class ScheduledNotificationJoinExperience:
    """
    Attributes:
        launch_data (None | str | Unset):
    """

    launch_data: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        launch_data: None | str | Unset
        if isinstance(self.launch_data, Unset):
            launch_data = UNSET
        else:
            launch_data = self.launch_data

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if launch_data is not UNSET:
            field_dict["launchData"] = launch_data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_launch_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        launch_data = _parse_launch_data(d.pop("launchData", UNSET))

        scheduled_notification_join_experience = cls(
            launch_data=launch_data,
        )

        return scheduled_notification_join_experience
