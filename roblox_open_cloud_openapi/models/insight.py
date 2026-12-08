from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.insight_type import InsightType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.abuse_report_evidence import AbuseReportEvidence
    from ..models.ads_performance_evidence import AdsPerformanceEvidence
    from ..models.benchmark_evidence import BenchmarkEvidence
    from ..models.experience_quality_evidence import ExperienceQualityEvidence
    from ..models.low_end_android_crash_rate_evidence import LowEndAndroidCrashRateEvidence
    from ..models.metrics_summary_evidence import MetricsSummaryEvidence
    from ..models.percent_change_evidence import PercentChangeEvidence
    from ..models.period_high_evidence import PeriodHighEvidence
    from ..models.recommendation import Recommendation
    from ..models.summary_report_evidence import SummaryReportEvidence


T = TypeVar("T", bound="Insight")


@_attrs_define
class Insight:
    """The message that represents a single insight.

    Attributes:
        id (str | Unset):
        universe_id (int | Unset):
        insight_type (InsightType | Unset): Represents the different types of insights.
        created_utc_time (str | Unset):
        recommendations (list[Recommendation] | Unset):
        snooze_key (str | Unset):
        variant (str | Unset):
        benchmark_evidence (BenchmarkEvidence | Unset): Evidence for benchmark insights.
        percent_change_evidence (PercentChangeEvidence | Unset): Evidence for percent change insights.
        period_high_evidence (PeriodHighEvidence | Unset): Evidence for period high insights.
        experience_quality_evidence (ExperienceQualityEvidence | Unset): Evidence for experience quality insights.
        low_end_android_crash_rate_evidence (LowEndAndroidCrashRateEvidence | Unset): Evidence for low end Android crash
            rate insights.
        summary_report_evidence (SummaryReportEvidence | Unset): Evidence for generated overview report insights.
        abuse_report_evidence (AbuseReportEvidence | Unset): Evidence for abuse report insights.
        metrics_summary_evidence (MetricsSummaryEvidence | Unset): Evidence for MetricsSummary insights.
        ads_performance_evidence (AdsPerformanceEvidence | Unset): Evidence for ads performance insights.
    """

    id: str | Unset = UNSET
    universe_id: int | Unset = UNSET
    insight_type: InsightType | Unset = UNSET
    created_utc_time: str | Unset = UNSET
    recommendations: list[Recommendation] | Unset = UNSET
    snooze_key: str | Unset = UNSET
    variant: str | Unset = UNSET
    benchmark_evidence: BenchmarkEvidence | Unset = UNSET
    percent_change_evidence: PercentChangeEvidence | Unset = UNSET
    period_high_evidence: PeriodHighEvidence | Unset = UNSET
    experience_quality_evidence: ExperienceQualityEvidence | Unset = UNSET
    low_end_android_crash_rate_evidence: LowEndAndroidCrashRateEvidence | Unset = UNSET
    summary_report_evidence: SummaryReportEvidence | Unset = UNSET
    abuse_report_evidence: AbuseReportEvidence | Unset = UNSET
    metrics_summary_evidence: MetricsSummaryEvidence | Unset = UNSET
    ads_performance_evidence: AdsPerformanceEvidence | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        universe_id = self.universe_id

        insight_type: str | Unset = UNSET
        if not isinstance(self.insight_type, Unset):
            insight_type = self.insight_type.value

        created_utc_time = self.created_utc_time

        recommendations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.recommendations, Unset):
            recommendations = []
            for recommendations_item_data in self.recommendations:
                recommendations_item = recommendations_item_data.to_dict()
                recommendations.append(recommendations_item)

        snooze_key = self.snooze_key

        variant = self.variant

        benchmark_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.benchmark_evidence, Unset):
            benchmark_evidence = self.benchmark_evidence.to_dict()

        percent_change_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.percent_change_evidence, Unset):
            percent_change_evidence = self.percent_change_evidence.to_dict()

        period_high_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.period_high_evidence, Unset):
            period_high_evidence = self.period_high_evidence.to_dict()

        experience_quality_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.experience_quality_evidence, Unset):
            experience_quality_evidence = self.experience_quality_evidence.to_dict()

        low_end_android_crash_rate_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.low_end_android_crash_rate_evidence, Unset):
            low_end_android_crash_rate_evidence = self.low_end_android_crash_rate_evidence.to_dict()

        summary_report_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary_report_evidence, Unset):
            summary_report_evidence = self.summary_report_evidence.to_dict()

        abuse_report_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.abuse_report_evidence, Unset):
            abuse_report_evidence = self.abuse_report_evidence.to_dict()

        metrics_summary_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metrics_summary_evidence, Unset):
            metrics_summary_evidence = self.metrics_summary_evidence.to_dict()

        ads_performance_evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ads_performance_evidence, Unset):
            ads_performance_evidence = self.ads_performance_evidence.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if insight_type is not UNSET:
            field_dict["insightType"] = insight_type
        if created_utc_time is not UNSET:
            field_dict["createdUtcTime"] = created_utc_time
        if recommendations is not UNSET:
            field_dict["recommendations"] = recommendations
        if snooze_key is not UNSET:
            field_dict["snoozeKey"] = snooze_key
        if variant is not UNSET:
            field_dict["variant"] = variant
        if benchmark_evidence is not UNSET:
            field_dict["benchmarkEvidence"] = benchmark_evidence
        if percent_change_evidence is not UNSET:
            field_dict["percentChangeEvidence"] = percent_change_evidence
        if period_high_evidence is not UNSET:
            field_dict["periodHighEvidence"] = period_high_evidence
        if experience_quality_evidence is not UNSET:
            field_dict["experienceQualityEvidence"] = experience_quality_evidence
        if low_end_android_crash_rate_evidence is not UNSET:
            field_dict["lowEndAndroidCrashRateEvidence"] = low_end_android_crash_rate_evidence
        if summary_report_evidence is not UNSET:
            field_dict["summaryReportEvidence"] = summary_report_evidence
        if abuse_report_evidence is not UNSET:
            field_dict["abuseReportEvidence"] = abuse_report_evidence
        if metrics_summary_evidence is not UNSET:
            field_dict["metricsSummaryEvidence"] = metrics_summary_evidence
        if ads_performance_evidence is not UNSET:
            field_dict["adsPerformanceEvidence"] = ads_performance_evidence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.abuse_report_evidence import AbuseReportEvidence  # noqa: PLC0415
        from ..models.ads_performance_evidence import AdsPerformanceEvidence  # noqa: PLC0415
        from ..models.benchmark_evidence import BenchmarkEvidence  # noqa: PLC0415
        from ..models.experience_quality_evidence import ExperienceQualityEvidence  # noqa: PLC0415
        from ..models.low_end_android_crash_rate_evidence import LowEndAndroidCrashRateEvidence  # noqa: PLC0415
        from ..models.metrics_summary_evidence import MetricsSummaryEvidence  # noqa: PLC0415
        from ..models.percent_change_evidence import PercentChangeEvidence  # noqa: PLC0415
        from ..models.period_high_evidence import PeriodHighEvidence  # noqa: PLC0415
        from ..models.recommendation import Recommendation  # noqa: PLC0415
        from ..models.summary_report_evidence import SummaryReportEvidence  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        universe_id = d.pop("universeId", UNSET)

        _insight_type = d.pop("insightType", UNSET)
        insight_type: InsightType | Unset
        if isinstance(_insight_type, Unset):
            insight_type = UNSET
        else:
            insight_type = InsightType(_insight_type)

        created_utc_time = d.pop("createdUtcTime", UNSET)

        _recommendations = d.pop("recommendations", UNSET)
        recommendations: list[Recommendation] | Unset = UNSET
        if _recommendations is not UNSET:
            recommendations = []
            for recommendations_item_data in _recommendations:
                recommendations_item = Recommendation.from_dict(recommendations_item_data)

                recommendations.append(recommendations_item)

        snooze_key = d.pop("snoozeKey", UNSET)

        variant = d.pop("variant", UNSET)

        _benchmark_evidence = d.pop("benchmarkEvidence", UNSET)
        benchmark_evidence: BenchmarkEvidence | Unset
        if isinstance(_benchmark_evidence, Unset):
            benchmark_evidence = UNSET
        else:
            benchmark_evidence = BenchmarkEvidence.from_dict(_benchmark_evidence)

        _percent_change_evidence = d.pop("percentChangeEvidence", UNSET)
        percent_change_evidence: PercentChangeEvidence | Unset
        if isinstance(_percent_change_evidence, Unset):
            percent_change_evidence = UNSET
        else:
            percent_change_evidence = PercentChangeEvidence.from_dict(_percent_change_evidence)

        _period_high_evidence = d.pop("periodHighEvidence", UNSET)
        period_high_evidence: PeriodHighEvidence | Unset
        if isinstance(_period_high_evidence, Unset):
            period_high_evidence = UNSET
        else:
            period_high_evidence = PeriodHighEvidence.from_dict(_period_high_evidence)

        _experience_quality_evidence = d.pop("experienceQualityEvidence", UNSET)
        experience_quality_evidence: ExperienceQualityEvidence | Unset
        if isinstance(_experience_quality_evidence, Unset):
            experience_quality_evidence = UNSET
        else:
            experience_quality_evidence = ExperienceQualityEvidence.from_dict(_experience_quality_evidence)

        _low_end_android_crash_rate_evidence = d.pop("lowEndAndroidCrashRateEvidence", UNSET)
        low_end_android_crash_rate_evidence: LowEndAndroidCrashRateEvidence | Unset
        if isinstance(_low_end_android_crash_rate_evidence, Unset):
            low_end_android_crash_rate_evidence = UNSET
        else:
            low_end_android_crash_rate_evidence = LowEndAndroidCrashRateEvidence.from_dict(
                _low_end_android_crash_rate_evidence
            )

        _summary_report_evidence = d.pop("summaryReportEvidence", UNSET)
        summary_report_evidence: SummaryReportEvidence | Unset
        if isinstance(_summary_report_evidence, Unset):
            summary_report_evidence = UNSET
        else:
            summary_report_evidence = SummaryReportEvidence.from_dict(_summary_report_evidence)

        _abuse_report_evidence = d.pop("abuseReportEvidence", UNSET)
        abuse_report_evidence: AbuseReportEvidence | Unset
        if isinstance(_abuse_report_evidence, Unset):
            abuse_report_evidence = UNSET
        else:
            abuse_report_evidence = AbuseReportEvidence.from_dict(_abuse_report_evidence)

        _metrics_summary_evidence = d.pop("metricsSummaryEvidence", UNSET)
        metrics_summary_evidence: MetricsSummaryEvidence | Unset
        if isinstance(_metrics_summary_evidence, Unset):
            metrics_summary_evidence = UNSET
        else:
            metrics_summary_evidence = MetricsSummaryEvidence.from_dict(_metrics_summary_evidence)

        _ads_performance_evidence = d.pop("adsPerformanceEvidence", UNSET)
        ads_performance_evidence: AdsPerformanceEvidence | Unset
        if isinstance(_ads_performance_evidence, Unset):
            ads_performance_evidence = UNSET
        else:
            ads_performance_evidence = AdsPerformanceEvidence.from_dict(_ads_performance_evidence)

        insight = cls(
            id=id,
            universe_id=universe_id,
            insight_type=insight_type,
            created_utc_time=created_utc_time,
            recommendations=recommendations,
            snooze_key=snooze_key,
            variant=variant,
            benchmark_evidence=benchmark_evidence,
            percent_change_evidence=percent_change_evidence,
            period_high_evidence=period_high_evidence,
            experience_quality_evidence=experience_quality_evidence,
            low_end_android_crash_rate_evidence=low_end_android_crash_rate_evidence,
            summary_report_evidence=summary_report_evidence,
            abuse_report_evidence=abuse_report_evidence,
            metrics_summary_evidence=metrics_summary_evidence,
            ads_performance_evidence=ads_performance_evidence,
        )

        return insight
