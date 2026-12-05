from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.luau_execution_session_task_error_code import LuauExecutionSessionTaskErrorCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="LuauExecutionSessionTaskError")


@_attrs_define
class LuauExecutionSessionTaskError:
    """Contains error details in case of failed execution.

    Attributes:
        code (LuauExecutionSessionTaskErrorCode | Unset): Indicates the category of a task execution error.

            ERROR_CODE_UNSPECIFIED

            SCRIPT_ERROR

            DEADLINE_EXCEEDED

            OUTPUT_SIZE_LIMIT_EXCEEDED

            INTERNAL_ERROR
        message (None | str | Unset): An error message containing more details about the error.
    """

    code: LuauExecutionSessionTaskErrorCode | Unset = UNSET
    message: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        code: str | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code.value

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _code = d.pop("code", UNSET)
        code: LuauExecutionSessionTaskErrorCode | Unset
        if isinstance(_code, Unset):
            code = UNSET
        else:
            code = LuauExecutionSessionTaskErrorCode(_code)

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        luau_execution_session_task_error = cls(
            code=code,
            message=message,
        )

        return luau_execution_session_task_error
