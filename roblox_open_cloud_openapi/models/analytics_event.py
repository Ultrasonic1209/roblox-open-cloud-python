from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.recommended_event_type import RecommendedEventType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AnalyticsEvent")


@_attrs_define
class AnalyticsEvent:
    """Analytics event model.

    Attributes:
        event_type (RecommendedEventType | Unset): The event type to use as filter for API requests.
        event_data_json (None | str | Unset): JSON mapping of the event data.
        timestamp (datetime.datetime | Unset): The timestamp of the event.
    """

    event_type: RecommendedEventType | Unset = UNSET
    event_data_json: None | str | Unset = UNSET
    timestamp: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        event_type: str | Unset = UNSET
        if not isinstance(self.event_type, Unset):
            event_type = self.event_type.value

        event_data_json: None | str | Unset
        if isinstance(self.event_data_json, Unset):
            event_data_json = UNSET
        else:
            event_data_json = self.event_data_json

        timestamp: str | Unset = UNSET
        if not isinstance(self.timestamp, Unset):
            timestamp = self.timestamp.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if event_type is not UNSET:
            field_dict["eventType"] = event_type
        if event_data_json is not UNSET:
            field_dict["eventDataJson"] = event_data_json
        if timestamp is not UNSET:
            field_dict["timestamp"] = timestamp

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _event_type = d.pop("eventType", UNSET)
        event_type: RecommendedEventType | Unset
        if isinstance(_event_type, Unset):
            event_type = UNSET
        else:
            event_type = RecommendedEventType(_event_type)

        def _parse_event_data_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        event_data_json = _parse_event_data_json(d.pop("eventDataJson", UNSET))

        _timestamp = d.pop("timestamp", UNSET)
        timestamp: datetime.datetime | Unset
        if isinstance(_timestamp, Unset):
            timestamp = UNSET
        else:
            timestamp = datetime.datetime.fromisoformat(_timestamp)

        analytics_event = cls(
            event_type=event_type,
            event_data_json=event_data_json,
            timestamp=timestamp,
        )

        return analytics_event
