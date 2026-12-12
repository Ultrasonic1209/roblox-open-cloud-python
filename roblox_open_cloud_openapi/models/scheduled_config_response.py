from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ScheduledConfigResponse")


@_attrs_define
class ScheduledConfigResponse:
    """Response for a single ScheduledConfig entry.

    Attributes:
        config_key (None | str | Unset): The creator config key to schedule.
        event_start_value (Any | Unset): The value that is published when the event starts.
        event_end_value (Any | Unset): The value that is published when the event ends.
    """

    config_key: None | str | Unset = UNSET
    event_start_value: Any | Unset = UNSET
    event_end_value: Any | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        config_key: None | str | Unset
        if isinstance(self.config_key, Unset):
            config_key = UNSET
        else:
            config_key = self.config_key

        event_start_value = self.event_start_value

        event_end_value = self.event_end_value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if config_key is not UNSET:
            field_dict["configKey"] = config_key
        if event_start_value is not UNSET:
            field_dict["eventStartValue"] = event_start_value
        if event_end_value is not UNSET:
            field_dict["eventEndValue"] = event_end_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_config_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        config_key = _parse_config_key(d.pop("configKey", UNSET))

        event_start_value = d.pop("eventStartValue", UNSET)

        event_end_value = d.pop("eventEndValue", UNSET)

        scheduled_config_response = cls(
            config_key=config_key,
            event_start_value=event_start_value,
            event_end_value=event_end_value,
        )

        return scheduled_config_response
