from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.luau_execution_session_task_log_message_type import LuauExecutionSessionTaskLogMessageType
from ..types import UNSET, Unset

T = TypeVar("T", bound="LogMessage")


@_attrs_define
class LogMessage:
    """A single log message along with its associated metadata

    Attributes:
        message (None | str | Unset): The log message
        create_time (datetime.datetime | None | Unset): The time at which the log message was produced Example:
            2023-07-05T12:34:56Z.
        message_type (LuauExecutionSessionTaskLogMessageType | Unset): The type of a structured log message.

            MESSAGE_TYPE_UNSPECIFIED

            OUTPUT

            INFO

            WARNING

            ERROR
    """

    message: None | str | Unset = UNSET
    create_time: datetime.datetime | None | Unset = UNSET
    message_type: LuauExecutionSessionTaskLogMessageType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        create_time: None | str | Unset
        if isinstance(self.create_time, Unset):
            create_time = UNSET
        elif isinstance(self.create_time, datetime.datetime):
            create_time = self.create_time.isoformat()
        else:
            create_time = self.create_time

        message_type: str | Unset = UNSET
        if not isinstance(self.message_type, Unset):
            message_type = self.message_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if message is not UNSET:
            field_dict["message"] = message
        if create_time is not UNSET:
            field_dict["createTime"] = create_time
        if message_type is not UNSET:
            field_dict["messageType"] = message_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        def _parse_create_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                create_time_type_0 = datetime.datetime.fromisoformat(data)

                return create_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        create_time = _parse_create_time(d.pop("createTime", UNSET))

        _message_type = d.pop("messageType", UNSET)
        message_type: LuauExecutionSessionTaskLogMessageType | Unset
        if isinstance(_message_type, Unset):
            message_type = UNSET
        else:
            message_type = LuauExecutionSessionTaskLogMessageType(_message_type)

        log_message = cls(
            message=message,
            create_time=create_time,
            message_type=message_type,
        )

        return log_message
