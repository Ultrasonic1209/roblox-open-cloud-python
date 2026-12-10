from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.analytics_event import AnalyticsEvent


T = TypeVar("T", bound="GetLiveEventsResponse")


@_attrs_define
class GetLiveEventsResponse:
    """The response contract for GetLiveEvents operation.

    Attributes:
        total_size (int | Unset): The total amount of events that were found.
        next_page_token (None | str | Unset): The token to get the next page of data.
        analytics_event (list[AnalyticsEvent] | None | Unset): The analytics events.
    """

    total_size: int | Unset = UNSET
    next_page_token: None | str | Unset = UNSET
    analytics_event: list[AnalyticsEvent] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        total_size = self.total_size

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        analytics_event: list[dict[str, Any]] | None | Unset
        if isinstance(self.analytics_event, Unset):
            analytics_event = UNSET
        elif isinstance(self.analytics_event, list):
            analytics_event = []
            for analytics_event_type_0_item_data in self.analytics_event:
                analytics_event_type_0_item = analytics_event_type_0_item_data.to_dict()
                analytics_event.append(analytics_event_type_0_item)

        else:
            analytics_event = self.analytics_event

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if total_size is not UNSET:
            field_dict["totalSize"] = total_size
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token
        if analytics_event is not UNSET:
            field_dict["analyticsEvent"] = analytics_event

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.analytics_event import AnalyticsEvent  # noqa: PLC0415

        d = dict(src_dict)
        total_size = d.pop("totalSize", UNSET)

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        def _parse_analytics_event(data: object) -> list[AnalyticsEvent] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                analytics_event_type_0 = []
                _analytics_event_type_0 = data
                for analytics_event_type_0_item_data in _analytics_event_type_0:
                    analytics_event_type_0_item = AnalyticsEvent.from_dict(analytics_event_type_0_item_data)

                    analytics_event_type_0.append(analytics_event_type_0_item)

                return analytics_event_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AnalyticsEvent] | None | Unset, data)

        analytics_event = _parse_analytics_event(d.pop("analyticsEvent", UNSET))

        get_live_events_response = cls(
            total_size=total_size,
            next_page_token=next_page_token,
            analytics_event=analytics_event,
        )

        return get_live_events_response
