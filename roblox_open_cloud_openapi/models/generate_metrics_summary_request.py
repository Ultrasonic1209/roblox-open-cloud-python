from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metrics_summary_input import MetricsSummaryInput


T = TypeVar("T", bound="GenerateMetricsSummaryRequest")


@_attrs_define
class GenerateMetricsSummaryRequest:
    """The request to generate a metrics summary.

    Attributes:
        universe_id (int | Unset):
        input_ (MetricsSummaryInput | Unset): Input for the workflow to generate a summary.
    """

    universe_id: int | Unset = UNSET
    input_: MetricsSummaryInput | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        input_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_, Unset):
            input_ = self.input_.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if input_ is not UNSET:
            field_dict["input"] = input_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metrics_summary_input import MetricsSummaryInput  # noqa: PLC0415

        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        _input_ = d.pop("input", UNSET)
        input_: MetricsSummaryInput | Unset
        if isinstance(_input_, Unset):
            input_ = UNSET
        else:
            input_ = MetricsSummaryInput.from_dict(_input_)

        generate_metrics_summary_request = cls(
            universe_id=universe_id,
            input_=input_,
        )

        return generate_metrics_summary_request
