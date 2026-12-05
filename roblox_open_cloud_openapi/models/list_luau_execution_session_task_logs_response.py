from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.luau_execution_session_task_log import LuauExecutionSessionTaskLog


T = TypeVar("T", bound="ListLuauExecutionSessionTaskLogsResponse")


@_attrs_define
class ListLuauExecutionSessionTaskLogsResponse:
    """A list of LuauExecutionSessionTaskLogs in the parent collection.

    Attributes:
        luau_execution_session_task_logs (list[LuauExecutionSessionTaskLog] | None | Unset): The
            LuauExecutionSessionTaskLogs from the specified
            LuauExecutionSessionTask.
        next_page_token (None | str | Unset): A token that you can send as a `pageToken` parameter to retrieve the next
            page. If this field is omitted, there are no subsequent pages.
    """

    luau_execution_session_task_logs: list[LuauExecutionSessionTaskLog] | None | Unset = UNSET
    next_page_token: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        luau_execution_session_task_logs: list[dict[str, Any]] | None | Unset
        if isinstance(self.luau_execution_session_task_logs, Unset):
            luau_execution_session_task_logs = UNSET
        elif isinstance(self.luau_execution_session_task_logs, list):
            luau_execution_session_task_logs = []
            for luau_execution_session_task_logs_type_0_item_data in self.luau_execution_session_task_logs:
                luau_execution_session_task_logs_type_0_item = (
                    luau_execution_session_task_logs_type_0_item_data.to_dict()
                )
                luau_execution_session_task_logs.append(luau_execution_session_task_logs_type_0_item)

        else:
            luau_execution_session_task_logs = self.luau_execution_session_task_logs

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if luau_execution_session_task_logs is not UNSET:
            field_dict["luauExecutionSessionTaskLogs"] = luau_execution_session_task_logs
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.luau_execution_session_task_log import LuauExecutionSessionTaskLog  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_luau_execution_session_task_logs(data: object) -> list[LuauExecutionSessionTaskLog] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                luau_execution_session_task_logs_type_0 = []
                _luau_execution_session_task_logs_type_0 = data
                for luau_execution_session_task_logs_type_0_item_data in _luau_execution_session_task_logs_type_0:
                    luau_execution_session_task_logs_type_0_item = LuauExecutionSessionTaskLog.from_dict(
                        luau_execution_session_task_logs_type_0_item_data
                    )

                    luau_execution_session_task_logs_type_0.append(luau_execution_session_task_logs_type_0_item)

                return luau_execution_session_task_logs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LuauExecutionSessionTaskLog] | None | Unset, data)

        luau_execution_session_task_logs = _parse_luau_execution_session_task_logs(
            d.pop("luauExecutionSessionTaskLogs", UNSET)
        )

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        list_luau_execution_session_task_logs_response = cls(
            luau_execution_session_task_logs=luau_execution_session_task_logs,
            next_page_token=next_page_token,
        )

        return list_luau_execution_session_task_logs_response
