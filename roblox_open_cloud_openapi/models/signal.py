from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.signal_type import SignalType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.benchmark_data import BenchmarkData
    from ..models.generic_signal_data import GenericSignalData
    from ..models.kpi_change_data import KpiChangeData
    from ..models.onboarding_funnel_data import OnboardingFunnelData
    from ..models.outlier_data import OutlierData
    from ..models.player_feedback_examples import PlayerFeedbackExamples
    from ..models.ratio_kpi_change_attribution_data import RatioKpiChangeAttributionData
    from ..models.retention_power_curve_data import RetentionPowerCurveData
    from ..models.seasonal_benchmark_comparison_data import SeasonalBenchmarkComparisonData
    from ..models.significant_funnel_step_data import SignificantFunnelStepData
    from ..models.under_performing_segment_data import UnderPerformingSegmentData
    from ..models.virtual_event_data import VirtualEventData


T = TypeVar("T", bound="Signal")


@_attrs_define
class Signal:
    """A signal that is used to generate the report.

    Attributes:
        metric (str | Unset):
        signal_type (SignalType | Unset): The type of signals used to generate the report.
        start_utc_time (str | Unset):
        end_utc_time (str | Unset):
        kpi_change (KpiChangeData | Unset): The data definition for KPI change signal.
        outlier (OutlierData | Unset): The data definition for outlier signal.
        benchmark (BenchmarkData | Unset): The data definition for benchmark signal.
        virtual_event (VirtualEventData | Unset): The data definition for virtual event signal.
        under_performing_segment (UnderPerformingSegmentData | Unset): The data definition for underperforming segments
            signal.
        player_feedback_examples (PlayerFeedbackExamples | Unset): The data definition for examples for the player
            feedback summary signal.
        onboarding_funnel (OnboardingFunnelData | Unset): The data definition for onboarding funnel signal [DEPRECATED].
        retention_power_curve (RetentionPowerCurveData | Unset): The data definition for retention power curve signal.
        ratio_kpi_change_attribution (RatioKpiChangeAttributionData | Unset): The data definition for ratio KPI change
            signals.
            Numerator/denominator metric definition will be inferred from the `metric` field in parent Signal message.
            e.g. D1 retention = L0 returning users / L1 new users.
        seasonal_benchmark_comparison (SeasonalBenchmarkComparisonData | Unset): The data definition for KPI change
            benchmark comparisons during seasonal moments (e.g. Holidays).
        significant_funnel_step (SignificantFunnelStepData | Unset): The data definition for significant funnel steps
            that are correlated with metrics.
        generic_signal (GenericSignalData | Unset): The data definition for generic signal type that is meant to be a
            flexible signal that can be used for free form
            text signal.
    """

    metric: str | Unset = UNSET
    signal_type: SignalType | Unset = UNSET
    start_utc_time: str | Unset = UNSET
    end_utc_time: str | Unset = UNSET
    kpi_change: KpiChangeData | Unset = UNSET
    outlier: OutlierData | Unset = UNSET
    benchmark: BenchmarkData | Unset = UNSET
    virtual_event: VirtualEventData | Unset = UNSET
    under_performing_segment: UnderPerformingSegmentData | Unset = UNSET
    player_feedback_examples: PlayerFeedbackExamples | Unset = UNSET
    onboarding_funnel: OnboardingFunnelData | Unset = UNSET
    retention_power_curve: RetentionPowerCurveData | Unset = UNSET
    ratio_kpi_change_attribution: RatioKpiChangeAttributionData | Unset = UNSET
    seasonal_benchmark_comparison: SeasonalBenchmarkComparisonData | Unset = UNSET
    significant_funnel_step: SignificantFunnelStepData | Unset = UNSET
    generic_signal: GenericSignalData | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        metric = self.metric

        signal_type: str | Unset = UNSET
        if not isinstance(self.signal_type, Unset):
            signal_type = self.signal_type.value

        start_utc_time = self.start_utc_time

        end_utc_time = self.end_utc_time

        kpi_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kpi_change, Unset):
            kpi_change = self.kpi_change.to_dict()

        outlier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.outlier, Unset):
            outlier = self.outlier.to_dict()

        benchmark: dict[str, Any] | Unset = UNSET
        if not isinstance(self.benchmark, Unset):
            benchmark = self.benchmark.to_dict()

        virtual_event: dict[str, Any] | Unset = UNSET
        if not isinstance(self.virtual_event, Unset):
            virtual_event = self.virtual_event.to_dict()

        under_performing_segment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.under_performing_segment, Unset):
            under_performing_segment = self.under_performing_segment.to_dict()

        player_feedback_examples: dict[str, Any] | Unset = UNSET
        if not isinstance(self.player_feedback_examples, Unset):
            player_feedback_examples = self.player_feedback_examples.to_dict()

        onboarding_funnel: dict[str, Any] | Unset = UNSET
        if not isinstance(self.onboarding_funnel, Unset):
            onboarding_funnel = self.onboarding_funnel.to_dict()

        retention_power_curve: dict[str, Any] | Unset = UNSET
        if not isinstance(self.retention_power_curve, Unset):
            retention_power_curve = self.retention_power_curve.to_dict()

        ratio_kpi_change_attribution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ratio_kpi_change_attribution, Unset):
            ratio_kpi_change_attribution = self.ratio_kpi_change_attribution.to_dict()

        seasonal_benchmark_comparison: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seasonal_benchmark_comparison, Unset):
            seasonal_benchmark_comparison = self.seasonal_benchmark_comparison.to_dict()

        significant_funnel_step: dict[str, Any] | Unset = UNSET
        if not isinstance(self.significant_funnel_step, Unset):
            significant_funnel_step = self.significant_funnel_step.to_dict()

        generic_signal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.generic_signal, Unset):
            generic_signal = self.generic_signal.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if metric is not UNSET:
            field_dict["metric"] = metric
        if signal_type is not UNSET:
            field_dict["signalType"] = signal_type
        if start_utc_time is not UNSET:
            field_dict["startUtcTime"] = start_utc_time
        if end_utc_time is not UNSET:
            field_dict["endUtcTime"] = end_utc_time
        if kpi_change is not UNSET:
            field_dict["kpiChange"] = kpi_change
        if outlier is not UNSET:
            field_dict["outlier"] = outlier
        if benchmark is not UNSET:
            field_dict["benchmark"] = benchmark
        if virtual_event is not UNSET:
            field_dict["virtualEvent"] = virtual_event
        if under_performing_segment is not UNSET:
            field_dict["underPerformingSegment"] = under_performing_segment
        if player_feedback_examples is not UNSET:
            field_dict["playerFeedbackExamples"] = player_feedback_examples
        if onboarding_funnel is not UNSET:
            field_dict["onboardingFunnel"] = onboarding_funnel
        if retention_power_curve is not UNSET:
            field_dict["retentionPowerCurve"] = retention_power_curve
        if ratio_kpi_change_attribution is not UNSET:
            field_dict["ratioKpiChangeAttribution"] = ratio_kpi_change_attribution
        if seasonal_benchmark_comparison is not UNSET:
            field_dict["seasonalBenchmarkComparison"] = seasonal_benchmark_comparison
        if significant_funnel_step is not UNSET:
            field_dict["significantFunnelStep"] = significant_funnel_step
        if generic_signal is not UNSET:
            field_dict["genericSignal"] = generic_signal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.benchmark_data import BenchmarkData  # noqa: PLC0415
        from ..models.generic_signal_data import GenericSignalData  # noqa: PLC0415
        from ..models.kpi_change_data import KpiChangeData  # noqa: PLC0415
        from ..models.onboarding_funnel_data import OnboardingFunnelData  # noqa: PLC0415
        from ..models.outlier_data import OutlierData  # noqa: PLC0415
        from ..models.player_feedback_examples import PlayerFeedbackExamples  # noqa: PLC0415
        from ..models.ratio_kpi_change_attribution_data import RatioKpiChangeAttributionData  # noqa: PLC0415
        from ..models.retention_power_curve_data import RetentionPowerCurveData  # noqa: PLC0415
        from ..models.seasonal_benchmark_comparison_data import SeasonalBenchmarkComparisonData  # noqa: PLC0415
        from ..models.significant_funnel_step_data import SignificantFunnelStepData  # noqa: PLC0415
        from ..models.under_performing_segment_data import UnderPerformingSegmentData  # noqa: PLC0415
        from ..models.virtual_event_data import VirtualEventData  # noqa: PLC0415

        d = dict(src_dict)
        metric = d.pop("metric", UNSET)

        _signal_type = d.pop("signalType", UNSET)
        signal_type: SignalType | Unset
        if isinstance(_signal_type, Unset):
            signal_type = UNSET
        else:
            signal_type = SignalType(_signal_type)

        start_utc_time = d.pop("startUtcTime", UNSET)

        end_utc_time = d.pop("endUtcTime", UNSET)

        _kpi_change = d.pop("kpiChange", UNSET)
        kpi_change: KpiChangeData | Unset
        if isinstance(_kpi_change, Unset):
            kpi_change = UNSET
        else:
            kpi_change = KpiChangeData.from_dict(_kpi_change)

        _outlier = d.pop("outlier", UNSET)
        outlier: OutlierData | Unset
        if isinstance(_outlier, Unset):
            outlier = UNSET
        else:
            outlier = OutlierData.from_dict(_outlier)

        _benchmark = d.pop("benchmark", UNSET)
        benchmark: BenchmarkData | Unset
        if isinstance(_benchmark, Unset):
            benchmark = UNSET
        else:
            benchmark = BenchmarkData.from_dict(_benchmark)

        _virtual_event = d.pop("virtualEvent", UNSET)
        virtual_event: VirtualEventData | Unset
        if isinstance(_virtual_event, Unset):
            virtual_event = UNSET
        else:
            virtual_event = VirtualEventData.from_dict(_virtual_event)

        _under_performing_segment = d.pop("underPerformingSegment", UNSET)
        under_performing_segment: UnderPerformingSegmentData | Unset
        if isinstance(_under_performing_segment, Unset):
            under_performing_segment = UNSET
        else:
            under_performing_segment = UnderPerformingSegmentData.from_dict(_under_performing_segment)

        _player_feedback_examples = d.pop("playerFeedbackExamples", UNSET)
        player_feedback_examples: PlayerFeedbackExamples | Unset
        if isinstance(_player_feedback_examples, Unset):
            player_feedback_examples = UNSET
        else:
            player_feedback_examples = PlayerFeedbackExamples.from_dict(_player_feedback_examples)

        _onboarding_funnel = d.pop("onboardingFunnel", UNSET)
        onboarding_funnel: OnboardingFunnelData | Unset
        if isinstance(_onboarding_funnel, Unset):
            onboarding_funnel = UNSET
        else:
            onboarding_funnel = OnboardingFunnelData.from_dict(_onboarding_funnel)

        _retention_power_curve = d.pop("retentionPowerCurve", UNSET)
        retention_power_curve: RetentionPowerCurveData | Unset
        if isinstance(_retention_power_curve, Unset):
            retention_power_curve = UNSET
        else:
            retention_power_curve = RetentionPowerCurveData.from_dict(_retention_power_curve)

        _ratio_kpi_change_attribution = d.pop("ratioKpiChangeAttribution", UNSET)
        ratio_kpi_change_attribution: RatioKpiChangeAttributionData | Unset
        if isinstance(_ratio_kpi_change_attribution, Unset):
            ratio_kpi_change_attribution = UNSET
        else:
            ratio_kpi_change_attribution = RatioKpiChangeAttributionData.from_dict(_ratio_kpi_change_attribution)

        _seasonal_benchmark_comparison = d.pop("seasonalBenchmarkComparison", UNSET)
        seasonal_benchmark_comparison: SeasonalBenchmarkComparisonData | Unset
        if isinstance(_seasonal_benchmark_comparison, Unset):
            seasonal_benchmark_comparison = UNSET
        else:
            seasonal_benchmark_comparison = SeasonalBenchmarkComparisonData.from_dict(_seasonal_benchmark_comparison)

        _significant_funnel_step = d.pop("significantFunnelStep", UNSET)
        significant_funnel_step: SignificantFunnelStepData | Unset
        if isinstance(_significant_funnel_step, Unset):
            significant_funnel_step = UNSET
        else:
            significant_funnel_step = SignificantFunnelStepData.from_dict(_significant_funnel_step)

        _generic_signal = d.pop("genericSignal", UNSET)
        generic_signal: GenericSignalData | Unset
        if isinstance(_generic_signal, Unset):
            generic_signal = UNSET
        else:
            generic_signal = GenericSignalData.from_dict(_generic_signal)

        signal = cls(
            metric=metric,
            signal_type=signal_type,
            start_utc_time=start_utc_time,
            end_utc_time=end_utc_time,
            kpi_change=kpi_change,
            outlier=outlier,
            benchmark=benchmark,
            virtual_event=virtual_event,
            under_performing_segment=under_performing_segment,
            player_feedback_examples=player_feedback_examples,
            onboarding_funnel=onboarding_funnel,
            retention_power_curve=retention_power_curve,
            ratio_kpi_change_attribution=ratio_kpi_change_attribution,
            seasonal_benchmark_comparison=seasonal_benchmark_comparison,
            significant_funnel_step=significant_funnel_step,
            generic_signal=generic_signal,
        )

        return signal
