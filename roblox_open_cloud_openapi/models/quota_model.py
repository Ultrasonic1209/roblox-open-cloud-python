from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.quota_duration_type import QuotaDurationType
from ..types import UNSET, Unset

T = TypeVar("T", bound="QuotaModel")


@_attrs_define
class QuotaModel:
    """
    Attributes:
        duration (QuotaDurationType | Unset):
        usage (int | Unset): The quota usage
        capacity (int | Unset): The quota capacity
        expiration_time (datetime.datetime | None | Unset): The expiration time, if any
    """

    duration: QuotaDurationType | Unset = UNSET
    usage: int | Unset = UNSET
    capacity: int | Unset = UNSET
    expiration_time: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        duration: str | Unset = UNSET
        if not isinstance(self.duration, Unset):
            duration = self.duration.value

        usage = self.usage

        capacity = self.capacity

        expiration_time: None | str | Unset
        if isinstance(self.expiration_time, Unset):
            expiration_time = UNSET
        elif isinstance(self.expiration_time, datetime.datetime):
            expiration_time = self.expiration_time.isoformat()
        else:
            expiration_time = self.expiration_time

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if duration is not UNSET:
            field_dict["duration"] = duration
        if usage is not UNSET:
            field_dict["usage"] = usage
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if expiration_time is not UNSET:
            field_dict["expirationTime"] = expiration_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _duration = d.pop("duration", UNSET)
        duration: QuotaDurationType | Unset
        if isinstance(_duration, Unset):
            duration = UNSET
        else:
            duration = QuotaDurationType(_duration)

        usage = d.pop("usage", UNSET)

        capacity = d.pop("capacity", UNSET)

        def _parse_expiration_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiration_time_type_0 = datetime.datetime.fromisoformat(data)

                return expiration_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expiration_time = _parse_expiration_time(d.pop("expirationTime", UNSET))

        quota_model = cls(
            duration=duration,
            usage=usage,
            capacity=capacity,
            expiration_time=expiration_time,
        )

        return quota_model
