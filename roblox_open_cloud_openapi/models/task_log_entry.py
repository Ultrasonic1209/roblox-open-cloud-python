from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaskLogEntry")


@_attrs_define
class TaskLogEntry:
    """A single log entry emitted by a task. Uses the same entry shape as the `ListGameServerLogs` API, so a
    client can parse both identically.

        Attributes:
            message_timestamp_ms (datetime.datetime): When the entry was produced. Despite the `Ms` suffix, the value on the
                wire is an ISO-8601
                timestamp string, not epoch milliseconds.
            severity (int): Severity as an integer: Output=0, Info=1, Warning=2, Error=3. See
                Dmaas.Models.TaskLogSeverity. Serialized as a number, not a string.
            message (None | str): Log message text.
            stack_trace (None | str | Unset): Stack trace for the entry. Reserved; not currently populated.
            message_template (None | str | Unset): Structured-logging message template (e.g. "User {UserId} joined").
                Reserved; not currently
                populated.
            context (None | str | Unset): Serialized structured-logging context (key/value properties). Reserved; not
                currently populated.
    """

    message_timestamp_ms: datetime.datetime
    severity: int
    message: None | str
    stack_trace: None | str | Unset = UNSET
    message_template: None | str | Unset = UNSET
    context: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        message_timestamp_ms = self.message_timestamp_ms.isoformat()

        severity = self.severity

        message: None | str
        message = self.message

        stack_trace: None | str | Unset
        if isinstance(self.stack_trace, Unset):
            stack_trace = UNSET
        else:
            stack_trace = self.stack_trace

        message_template: None | str | Unset
        if isinstance(self.message_template, Unset):
            message_template = UNSET
        else:
            message_template = self.message_template

        context: None | str | Unset
        if isinstance(self.context, Unset):
            context = UNSET
        else:
            context = self.context

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "messageTimestampMs": message_timestamp_ms,
                "severity": severity,
                "message": message,
            }
        )
        if stack_trace is not UNSET:
            field_dict["stackTrace"] = stack_trace
        if message_template is not UNSET:
            field_dict["messageTemplate"] = message_template
        if context is not UNSET:
            field_dict["context"] = context

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message_timestamp_ms = datetime.datetime.fromisoformat(d.pop("messageTimestampMs"))

        severity = d.pop("severity")

        def _parse_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        message = _parse_message(d.pop("message"))

        def _parse_stack_trace(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stack_trace = _parse_stack_trace(d.pop("stackTrace", UNSET))

        def _parse_message_template(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message_template = _parse_message_template(d.pop("messageTemplate", UNSET))

        def _parse_context(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        context = _parse_context(d.pop("context", UNSET))

        task_log_entry = cls(
            message_timestamp_ms=message_timestamp_ms,
            severity=severity,
            message=message,
            stack_trace=stack_trace,
            message_template=message_template,
            context=context,
        )

        return task_log_entry
