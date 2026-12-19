from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="Datapoint")


@_attrs_define
class Datapoint:
    """The value for each dimension, including all values and the dimension information

    Attributes:
        timestamp (datetime.datetime): time for the data
        value (float): Value for the datapoint
    """

    timestamp: datetime.datetime
    value: float

    def to_dict(self) -> dict[str, Any]:
        timestamp = self.timestamp.isoformat()

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "timestamp": timestamp,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        timestamp = datetime.datetime.fromisoformat(d.pop("timestamp"))

        value = d.pop("value")

        datapoint = cls(
            timestamp=timestamp,
            value=value,
        )

        return datapoint
