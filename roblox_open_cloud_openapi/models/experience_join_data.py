from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExperienceJoinData")


@_attrs_define
class ExperienceJoinData:
    """
    Attributes:
        experience_event_id (int | Unset):
        launch_data (None | str | Unset):
    """

    experience_event_id: int | Unset = UNSET
    launch_data: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        experience_event_id = self.experience_event_id

        launch_data: None | str | Unset
        if isinstance(self.launch_data, Unset):
            launch_data = UNSET
        else:
            launch_data = self.launch_data

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if experience_event_id is not UNSET:
            field_dict["experienceEventId"] = experience_event_id
        if launch_data is not UNSET:
            field_dict["launchData"] = launch_data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        experience_event_id = d.pop("experienceEventId", UNSET)

        def _parse_launch_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        launch_data = _parse_launch_data(d.pop("launchData", UNSET))

        experience_join_data = cls(
            experience_event_id=experience_event_id,
            launch_data=launch_data,
        )

        return experience_join_data
