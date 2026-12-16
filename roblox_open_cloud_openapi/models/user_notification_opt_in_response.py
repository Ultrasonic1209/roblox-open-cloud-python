from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UserNotificationOptInResponse")


@_attrs_define
class UserNotificationOptInResponse:
    """
    Attributes:
        is_opted_in (bool | Unset):
    """

    is_opted_in: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_opted_in = self.is_opted_in

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_opted_in is not UNSET:
            field_dict["isOptedIn"] = is_opted_in

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_opted_in = d.pop("isOptedIn", UNSET)

        user_notification_opt_in_response = cls(
            is_opted_in=is_opted_in,
        )

        return user_notification_opt_in_response
