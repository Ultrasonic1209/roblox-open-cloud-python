from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.task_log_entry import TaskLogEntry


T = TypeVar("T", bound="GameServerTaskLogsResponse")


@_attrs_define
class GameServerTaskLogsResponse:
    """A paginated list of log entries for a GameServer task. Uses the same envelope as the
    `ListGameServerLogs` API.

        Attributes:
            game_server_logs (list[TaskLogEntry] | None | Unset): Log entries emitted by the task's script.
            next_page_token (None | str | Unset): Token to retrieve the next page of results. Absent when there are no more
                pages.
    """

    game_server_logs: list[TaskLogEntry] | None | Unset = UNSET
    next_page_token: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        game_server_logs: list[dict[str, Any]] | None | Unset
        if isinstance(self.game_server_logs, Unset):
            game_server_logs = UNSET
        elif isinstance(self.game_server_logs, list):
            game_server_logs = []
            for game_server_logs_type_0_item_data in self.game_server_logs:
                game_server_logs_type_0_item = game_server_logs_type_0_item_data.to_dict()
                game_server_logs.append(game_server_logs_type_0_item)

        else:
            game_server_logs = self.game_server_logs

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if game_server_logs is not UNSET:
            field_dict["gameServerLogs"] = game_server_logs
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.task_log_entry import TaskLogEntry  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_game_server_logs(data: object) -> list[TaskLogEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                game_server_logs_type_0 = []
                _game_server_logs_type_0 = data
                for game_server_logs_type_0_item_data in _game_server_logs_type_0:
                    game_server_logs_type_0_item = TaskLogEntry.from_dict(game_server_logs_type_0_item_data)

                    game_server_logs_type_0.append(game_server_logs_type_0_item)

                return game_server_logs_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TaskLogEntry] | None | Unset, data)

        game_server_logs = _parse_game_server_logs(d.pop("gameServerLogs", UNSET))

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        game_server_task_logs_response = cls(
            game_server_logs=game_server_logs,
            next_page_token=next_page_token,
        )

        return game_server_task_logs_response
