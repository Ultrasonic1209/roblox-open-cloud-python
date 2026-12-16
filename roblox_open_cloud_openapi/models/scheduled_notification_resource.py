from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scheduled_notification_payload import ScheduledNotificationPayload


T = TypeVar("T", bound="ScheduledNotificationResource")


@_attrs_define
class ScheduledNotificationResource:
    """
    Attributes:
        path (None | str | Unset):
        id (None | str | Unset):
        user (None | str | Unset):
        universe (None | str | Unset):
        payload (None | ScheduledNotificationPayload | Unset):
        schedule_time (datetime.datetime | None | Unset):
        state (None | str | Unset):
    """

    path: None | str | Unset = UNSET
    id: None | str | Unset = UNSET
    user: None | str | Unset = UNSET
    universe: None | str | Unset = UNSET
    payload: None | ScheduledNotificationPayload | Unset = UNSET
    schedule_time: datetime.datetime | None | Unset = UNSET
    state: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.scheduled_notification_payload import ScheduledNotificationPayload  # noqa: PLC0415

        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        user: None | str | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        universe: None | str | Unset
        if isinstance(self.universe, Unset):
            universe = UNSET
        else:
            universe = self.universe

        payload: dict[str, Any] | None | Unset
        if isinstance(self.payload, Unset):
            payload = UNSET
        elif isinstance(self.payload, ScheduledNotificationPayload):
            payload = self.payload.to_dict()
        else:
            payload = self.payload

        schedule_time: None | str | Unset
        if isinstance(self.schedule_time, Unset):
            schedule_time = UNSET
        elif isinstance(self.schedule_time, datetime.datetime):
            schedule_time = self.schedule_time.isoformat()
        else:
            schedule_time = self.schedule_time

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if path is not UNSET:
            field_dict["path"] = path
        if id is not UNSET:
            field_dict["id"] = id
        if user is not UNSET:
            field_dict["user"] = user
        if universe is not UNSET:
            field_dict["universe"] = universe
        if payload is not UNSET:
            field_dict["payload"] = payload
        if schedule_time is not UNSET:
            field_dict["scheduleTime"] = schedule_time
        if state is not UNSET:
            field_dict["state"] = state

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scheduled_notification_payload import ScheduledNotificationPayload  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        def _parse_universe(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        universe = _parse_universe(d.pop("universe", UNSET))

        def _parse_payload(data: object) -> None | ScheduledNotificationPayload | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payload_type_1 = ScheduledNotificationPayload.from_dict(data)

                return payload_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ScheduledNotificationPayload | Unset, data)

        payload = _parse_payload(d.pop("payload", UNSET))

        def _parse_schedule_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                schedule_time_type_0 = datetime.datetime.fromisoformat(data)

                return schedule_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        schedule_time = _parse_schedule_time(d.pop("scheduleTime", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        scheduled_notification_resource = cls(
            path=path,
            id=id,
            user=user,
            universe=universe,
            payload=payload,
            schedule_time=schedule_time,
            state=state,
        )

        return scheduled_notification_resource
