from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LuauExecutionSessionTaskOutput")


@_attrs_define
class LuauExecutionSessionTaskOutput:
    """Contains the output of a task's execution.

    Attributes:
        results (list[Any] | None | Unset): Return values from the script that was run. Return values that are not
            JSON serializable (such as Data Model Instances) will be returned as
            nulls.
    """

    results: list[Any] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        results: list[Any] | None | Unset
        if isinstance(self.results, Unset):
            results = UNSET
        elif isinstance(self.results, list):
            results = self.results

        else:
            results = self.results

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if results is not UNSET:
            field_dict["results"] = results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_results(data: object) -> list[Any] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                results_type_0 = cast(list[Any], data)

                return results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Any] | None | Unset, data)

        results = _parse_results(d.pop("results", UNSET))

        luau_execution_session_task_output = cls(
            results=results,
        )

        return luau_execution_session_task_output
