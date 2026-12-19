from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeveloperSubscriptionsApiBreakdownValue")


@_attrs_define
class DeveloperSubscriptionsApiBreakdownValue:
    """The model that holds the breakdown information for the metric response

    Attributes:
        dimension (None | str): Dimension value for this breakdown. We return the dimension name as a string.
        value (None | str): The display value for this dimension
    """

    dimension: None | str
    value: None | str

    def to_dict(self) -> dict[str, Any]:
        dimension: None | str
        dimension = self.dimension

        value: None | str
        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dimension": dimension,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_dimension(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dimension = _parse_dimension(d.pop("dimension"))

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        developer_subscriptions_api_breakdown_value = cls(
            dimension=dimension,
            value=value,
        )

        return developer_subscriptions_api_breakdown_value
