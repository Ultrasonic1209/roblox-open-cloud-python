from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BenchmarkData")


@_attrs_define
class BenchmarkData:
    """The data definition for benchmark signal.

    Attributes:
        current_percentile (int | Unset):
        current_value (float | Unset):
    """

    current_percentile: int | Unset = UNSET
    current_value: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        current_percentile = self.current_percentile

        current_value = self.current_value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if current_percentile is not UNSET:
            field_dict["currentPercentile"] = current_percentile
        if current_value is not UNSET:
            field_dict["currentValue"] = current_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        current_percentile = d.pop("currentPercentile", UNSET)

        current_value = d.pop("currentValue", UNSET)

        benchmark_data = cls(
            current_percentile=current_percentile,
            current_value=current_value,
        )

        return benchmark_data
