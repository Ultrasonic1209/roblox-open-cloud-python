from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.raqi_query import RaqiQuery


T = TypeVar("T", bound="SignificantFunnelStepData")


@_attrs_define
class SignificantFunnelStepData:
    """The data definition for significant funnel steps that are correlated with metrics.

    Attributes:
        funnel_name (str | Unset):
        funnel_step (int | Unset):
        funnel_step_name (str | Unset):
        churn_rate (float | Unset):
        correlated_metrics (list[RaqiQuery] | Unset):
    """

    funnel_name: str | Unset = UNSET
    funnel_step: int | Unset = UNSET
    funnel_step_name: str | Unset = UNSET
    churn_rate: float | Unset = UNSET
    correlated_metrics: list[RaqiQuery] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        funnel_name = self.funnel_name

        funnel_step = self.funnel_step

        funnel_step_name = self.funnel_step_name

        churn_rate = self.churn_rate

        correlated_metrics: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.correlated_metrics, Unset):
            correlated_metrics = []
            for correlated_metrics_item_data in self.correlated_metrics:
                correlated_metrics_item = correlated_metrics_item_data.to_dict()
                correlated_metrics.append(correlated_metrics_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if funnel_name is not UNSET:
            field_dict["funnelName"] = funnel_name
        if funnel_step is not UNSET:
            field_dict["funnelStep"] = funnel_step
        if funnel_step_name is not UNSET:
            field_dict["funnelStepName"] = funnel_step_name
        if churn_rate is not UNSET:
            field_dict["churnRate"] = churn_rate
        if correlated_metrics is not UNSET:
            field_dict["correlatedMetrics"] = correlated_metrics

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.raqi_query import RaqiQuery  # noqa: PLC0415

        d = dict(src_dict)
        funnel_name = d.pop("funnelName", UNSET)

        funnel_step = d.pop("funnelStep", UNSET)

        funnel_step_name = d.pop("funnelStepName", UNSET)

        churn_rate = d.pop("churnRate", UNSET)

        _correlated_metrics = d.pop("correlatedMetrics", UNSET)
        correlated_metrics: list[RaqiQuery] | Unset = UNSET
        if _correlated_metrics is not UNSET:
            correlated_metrics = []
            for correlated_metrics_item_data in _correlated_metrics:
                correlated_metrics_item = RaqiQuery.from_dict(correlated_metrics_item_data)

                correlated_metrics.append(correlated_metrics_item)

        significant_funnel_step_data = cls(
            funnel_name=funnel_name,
            funnel_step=funnel_step,
            funnel_step_name=funnel_step_name,
            churn_rate=churn_rate,
            correlated_metrics=correlated_metrics,
        )

        return significant_funnel_step_data
