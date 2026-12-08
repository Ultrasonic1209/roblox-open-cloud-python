from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.breakdown_function import BreakdownFunction
from ..types import UNSET, Unset

T = TypeVar("T", bound="QueryBreakdown")


@_attrs_define
class QueryBreakdown:
    """
    Attributes:
        dimensions (list[str] | Unset):
        function (BreakdownFunction | Unset):
        function_params (list[str] | Unset):
    """

    dimensions: list[str] | Unset = UNSET
    function: BreakdownFunction | Unset = UNSET
    function_params: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dimensions: list[str] | Unset = UNSET
        if not isinstance(self.dimensions, Unset):
            dimensions = self.dimensions

        function: str | Unset = UNSET
        if not isinstance(self.function, Unset):
            function = self.function.value

        function_params: list[str] | Unset = UNSET
        if not isinstance(self.function_params, Unset):
            function_params = self.function_params

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if function is not UNSET:
            field_dict["function"] = function
        if function_params is not UNSET:
            field_dict["functionParams"] = function_params

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dimensions = cast(list[str], d.pop("dimensions", UNSET))

        _function = d.pop("function", UNSET)
        function: BreakdownFunction | Unset
        if isinstance(_function, Unset):
            function = UNSET
        else:
            function = BreakdownFunction(_function)

        function_params = cast(list[str], d.pop("functionParams", UNSET))

        query_breakdown = cls(
            dimensions=dimensions,
            function=function,
            function_params=function_params,
        )

        return query_breakdown
