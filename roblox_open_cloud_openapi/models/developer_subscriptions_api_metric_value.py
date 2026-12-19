from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.datapoint import Datapoint
    from ..models.developer_subscriptions_api_breakdown_value import DeveloperSubscriptionsApiBreakdownValue


T = TypeVar("T", bound="DeveloperSubscriptionsApiMetricValue")


@_attrs_define
class DeveloperSubscriptionsApiMetricValue:
    """The value for each dimension, including all values and the dimension information

    Attributes:
        breakdowns (list[DeveloperSubscriptionsApiBreakdownValue] | None): The breakdown Value. This is based on the
            breakdown dimension
        datapoints (list[Datapoint] | None): The list of data points that contains all the values
    """

    breakdowns: list[DeveloperSubscriptionsApiBreakdownValue] | None
    datapoints: list[Datapoint] | None

    def to_dict(self) -> dict[str, Any]:
        breakdowns: list[dict[str, Any]] | None
        if isinstance(self.breakdowns, list):
            breakdowns = []
            for breakdowns_type_0_item_data in self.breakdowns:
                breakdowns_type_0_item = breakdowns_type_0_item_data.to_dict()
                breakdowns.append(breakdowns_type_0_item)

        else:
            breakdowns = self.breakdowns

        datapoints: list[dict[str, Any]] | None
        if isinstance(self.datapoints, list):
            datapoints = []
            for datapoints_type_0_item_data in self.datapoints:
                datapoints_type_0_item = datapoints_type_0_item_data.to_dict()
                datapoints.append(datapoints_type_0_item)

        else:
            datapoints = self.datapoints

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "breakdowns": breakdowns,
                "datapoints": datapoints,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.datapoint import Datapoint  # noqa: PLC0415
        from ..models.developer_subscriptions_api_breakdown_value import DeveloperSubscriptionsApiBreakdownValue  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_breakdowns(data: object) -> list[DeveloperSubscriptionsApiBreakdownValue] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                breakdowns_type_0 = []
                _breakdowns_type_0 = data
                for breakdowns_type_0_item_data in _breakdowns_type_0:
                    breakdowns_type_0_item = DeveloperSubscriptionsApiBreakdownValue.from_dict(
                        breakdowns_type_0_item_data
                    )

                    breakdowns_type_0.append(breakdowns_type_0_item)

                return breakdowns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeveloperSubscriptionsApiBreakdownValue] | None, data)

        breakdowns = _parse_breakdowns(d.pop("breakdowns"))

        def _parse_datapoints(data: object) -> list[Datapoint] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                datapoints_type_0 = []
                _datapoints_type_0 = data
                for datapoints_type_0_item_data in _datapoints_type_0:
                    datapoints_type_0_item = Datapoint.from_dict(datapoints_type_0_item_data)

                    datapoints_type_0.append(datapoints_type_0_item)

                return datapoints_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Datapoint] | None, data)

        datapoints = _parse_datapoints(d.pop("datapoints"))

        developer_subscriptions_api_metric_value = cls(
            breakdowns=breakdowns,
            datapoints=datapoints,
        )

        return developer_subscriptions_api_metric_value
