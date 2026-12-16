from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ScheduledNotificationParameterValue")


@_attrs_define
class ScheduledNotificationParameterValue:
    """
    Attributes:
        string_value (None | str | Unset):
    """

    string_value: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        string_value: None | str | Unset
        if isinstance(self.string_value, Unset):
            string_value = UNSET
        else:
            string_value = self.string_value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if string_value is not UNSET:
            field_dict["stringValue"] = string_value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_string_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        string_value = _parse_string_value(d.pop("stringValue", UNSET))

        scheduled_notification_parameter_value = cls(
            string_value=string_value,
        )

        return scheduled_notification_parameter_value
