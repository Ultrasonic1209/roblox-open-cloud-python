from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.price_experimentation_api_experiment_state import PriceExperimentationApiExperimentState

if TYPE_CHECKING:
    from ..models.price_change_count_breakdown import PriceChangeCountBreakdown


T = TypeVar("T", bound="GetExperimentSummaryResponse")


@_attrs_define
class GetExperimentSummaryResponse:
    """Response for the V2 `GetExperimentSummary` endpoint.

    Attributes:
        state (PriceExperimentationApiExperimentState): Represents the state of the experiment as it
            transitions through it's lifecycle.
        price_change_breakdown (None | PriceChangeCountBreakdown): Aggregate price-direction counts; `0/0/0` after a
            revert. Null
            before recommendations are ready.
        experiment_population_in_micro_units (int | None): Share of the universe's players exposed to non-control
            prices, in micro units.
            Only applicable during an experimentation phase.
        projected_revenue_lift (int | None): The projected revenue lift from the recommended price change
            in micro units. Null before recommendations are ready.
        holdout_start_time (datetime.datetime | None): The time the holdout started. Null before the holdout starts.
        allow_stop_holdout (bool): Whether a user-initiated StopHoldout is enabled.
        revenue_lift_in_micro_units (int | None): Observed overall revenue lift in micro units. Null until the post-
            holdout
            measurement of the experiment is available.
    """

    state: PriceExperimentationApiExperimentState
    price_change_breakdown: None | PriceChangeCountBreakdown
    experiment_population_in_micro_units: int | None
    projected_revenue_lift: int | None
    holdout_start_time: datetime.datetime | None
    allow_stop_holdout: bool
    revenue_lift_in_micro_units: int | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.price_change_count_breakdown import PriceChangeCountBreakdown  # noqa: PLC0415

        state = self.state.value

        price_change_breakdown: dict[str, Any] | None
        if isinstance(self.price_change_breakdown, PriceChangeCountBreakdown):
            price_change_breakdown = self.price_change_breakdown.to_dict()
        else:
            price_change_breakdown = self.price_change_breakdown

        experiment_population_in_micro_units: int | None
        experiment_population_in_micro_units = self.experiment_population_in_micro_units

        projected_revenue_lift: int | None
        projected_revenue_lift = self.projected_revenue_lift

        holdout_start_time: None | str
        if isinstance(self.holdout_start_time, datetime.datetime):
            holdout_start_time = self.holdout_start_time.isoformat()
        else:
            holdout_start_time = self.holdout_start_time

        allow_stop_holdout = self.allow_stop_holdout

        revenue_lift_in_micro_units: int | None
        revenue_lift_in_micro_units = self.revenue_lift_in_micro_units

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "state": state,
                "priceChangeBreakdown": price_change_breakdown,
                "experimentPopulationInMicroUnits": experiment_population_in_micro_units,
                "projectedRevenueLift": projected_revenue_lift,
                "holdoutStartTime": holdout_start_time,
                "allowStopHoldout": allow_stop_holdout,
                "revenueLiftInMicroUnits": revenue_lift_in_micro_units,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.price_change_count_breakdown import PriceChangeCountBreakdown  # noqa: PLC0415

        d = dict(src_dict)
        state = PriceExperimentationApiExperimentState(d.pop("state"))

        def _parse_price_change_breakdown(data: object) -> None | PriceChangeCountBreakdown:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                price_change_breakdown_type_1 = PriceChangeCountBreakdown.from_dict(data)

                return price_change_breakdown_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PriceChangeCountBreakdown, data)

        price_change_breakdown = _parse_price_change_breakdown(d.pop("priceChangeBreakdown"))

        def _parse_experiment_population_in_micro_units(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        experiment_population_in_micro_units = _parse_experiment_population_in_micro_units(
            d.pop("experimentPopulationInMicroUnits")
        )

        def _parse_projected_revenue_lift(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        projected_revenue_lift = _parse_projected_revenue_lift(d.pop("projectedRevenueLift"))

        def _parse_holdout_start_time(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                holdout_start_time_type_0 = datetime.datetime.fromisoformat(data)

                return holdout_start_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        holdout_start_time = _parse_holdout_start_time(d.pop("holdoutStartTime"))

        allow_stop_holdout = d.pop("allowStopHoldout")

        def _parse_revenue_lift_in_micro_units(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        revenue_lift_in_micro_units = _parse_revenue_lift_in_micro_units(d.pop("revenueLiftInMicroUnits"))

        get_experiment_summary_response = cls(
            state=state,
            price_change_breakdown=price_change_breakdown,
            experiment_population_in_micro_units=experiment_population_in_micro_units,
            projected_revenue_lift=projected_revenue_lift,
            holdout_start_time=holdout_start_time,
            allow_stop_holdout=allow_stop_holdout,
            revenue_lift_in_micro_units=revenue_lift_in_micro_units,
        )

        return get_experiment_summary_response
