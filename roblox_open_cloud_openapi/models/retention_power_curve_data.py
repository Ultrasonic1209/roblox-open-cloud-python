from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.power_curve_analysis_result import PowerCurveAnalysisResult
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.power_curve import PowerCurve


T = TypeVar("T", bound="RetentionPowerCurveData")


@_attrs_define
class RetentionPowerCurveData:
    """The data definition for retention power curve signal.

    Attributes:
        universe_curve (PowerCurve | Unset): The parameters used to fit a power curve.
        benchmark_curve (PowerCurve | Unset): The parameters used to fit a power curve.
        result (PowerCurveAnalysisResult | Unset): The different results from power curve analysis.
        x_intercept (float | Unset):
    """

    universe_curve: PowerCurve | Unset = UNSET
    benchmark_curve: PowerCurve | Unset = UNSET
    result: PowerCurveAnalysisResult | Unset = UNSET
    x_intercept: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_curve: dict[str, Any] | Unset = UNSET
        if not isinstance(self.universe_curve, Unset):
            universe_curve = self.universe_curve.to_dict()

        benchmark_curve: dict[str, Any] | Unset = UNSET
        if not isinstance(self.benchmark_curve, Unset):
            benchmark_curve = self.benchmark_curve.to_dict()

        result: str | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.value

        x_intercept = self.x_intercept

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_curve is not UNSET:
            field_dict["universeCurve"] = universe_curve
        if benchmark_curve is not UNSET:
            field_dict["benchmarkCurve"] = benchmark_curve
        if result is not UNSET:
            field_dict["result"] = result
        if x_intercept is not UNSET:
            field_dict["xIntercept"] = x_intercept

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.power_curve import PowerCurve  # noqa: PLC0415

        d = dict(src_dict)
        _universe_curve = d.pop("universeCurve", UNSET)
        universe_curve: PowerCurve | Unset
        if isinstance(_universe_curve, Unset):
            universe_curve = UNSET
        else:
            universe_curve = PowerCurve.from_dict(_universe_curve)

        _benchmark_curve = d.pop("benchmarkCurve", UNSET)
        benchmark_curve: PowerCurve | Unset
        if isinstance(_benchmark_curve, Unset):
            benchmark_curve = UNSET
        else:
            benchmark_curve = PowerCurve.from_dict(_benchmark_curve)

        _result = d.pop("result", UNSET)
        result: PowerCurveAnalysisResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = PowerCurveAnalysisResult(_result)

        x_intercept = d.pop("xIntercept", UNSET)

        retention_power_curve_data = cls(
            universe_curve=universe_curve,
            benchmark_curve=benchmark_curve,
            result=result,
            x_intercept=x_intercept,
        )

        return retention_power_curve_data
