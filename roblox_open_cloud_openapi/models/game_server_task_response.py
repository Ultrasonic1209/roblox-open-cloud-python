from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.game_server_task_error import GameServerTaskError
    from ..models.game_server_task_output import GameServerTaskOutput


T = TypeVar("T", bound="GameServerTaskResponse")


@_attrs_define
class GameServerTaskResponse:
    """
    Attributes:
        path (None | str):
        state (None | str):
        create_time (None | str):
        update_time (None | str):
        timeout_seconds (int | None | Unset):
        script (None | str | Unset):
        output (GameServerTaskOutput | None | Unset):
        error (GameServerTaskError | None | Unset):
    """

    path: None | str
    state: None | str
    create_time: None | str
    update_time: None | str
    timeout_seconds: int | None | Unset = UNSET
    script: None | str | Unset = UNSET
    output: GameServerTaskOutput | None | Unset = UNSET
    error: GameServerTaskError | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.game_server_task_error import GameServerTaskError  # noqa: PLC0415
        from ..models.game_server_task_output import GameServerTaskOutput  # noqa: PLC0415

        path: None | str
        path = self.path

        state: None | str
        state = self.state

        create_time: None | str
        create_time = self.create_time

        update_time: None | str
        update_time = self.update_time

        timeout_seconds: int | None | Unset
        if isinstance(self.timeout_seconds, Unset):
            timeout_seconds = UNSET
        else:
            timeout_seconds = self.timeout_seconds

        script: None | str | Unset
        if isinstance(self.script, Unset):
            script = UNSET
        else:
            script = self.script

        output: dict[str, Any] | None | Unset
        if isinstance(self.output, Unset):
            output = UNSET
        elif isinstance(self.output, GameServerTaskOutput):
            output = self.output.to_dict()
        else:
            output = self.output

        error: dict[str, Any] | None | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, GameServerTaskError):
            error = self.error.to_dict()
        else:
            error = self.error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "state": state,
                "createTime": create_time,
                "updateTime": update_time,
            }
        )
        if timeout_seconds is not UNSET:
            field_dict["timeoutSeconds"] = timeout_seconds
        if script is not UNSET:
            field_dict["script"] = script
        if output is not UNSET:
            field_dict["output"] = output
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.game_server_task_error import GameServerTaskError  # noqa: PLC0415
        from ..models.game_server_task_output import GameServerTaskOutput  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        path = _parse_path(d.pop("path"))

        def _parse_state(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        state = _parse_state(d.pop("state"))

        def _parse_create_time(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        create_time = _parse_create_time(d.pop("createTime"))

        def _parse_update_time(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        update_time = _parse_update_time(d.pop("updateTime"))

        def _parse_timeout_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        timeout_seconds = _parse_timeout_seconds(d.pop("timeoutSeconds", UNSET))

        def _parse_script(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script = _parse_script(d.pop("script", UNSET))

        def _parse_output(data: object) -> GameServerTaskOutput | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                output_type_1 = GameServerTaskOutput.from_dict(data)

                return output_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GameServerTaskOutput | None | Unset, data)

        output = _parse_output(d.pop("output", UNSET))

        def _parse_error(data: object) -> GameServerTaskError | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_1 = GameServerTaskError.from_dict(data)

                return error_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GameServerTaskError | None | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        game_server_task_response = cls(
            path=path,
            state=state,
            create_time=create_time,
            update_time=update_time,
            timeout_seconds=timeout_seconds,
            script=script,
            output=output,
            error=error,
        )

        return game_server_task_response
