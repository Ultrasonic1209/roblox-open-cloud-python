from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SubscribeResponse")


@_attrs_define
class SubscribeResponse:
    """Response object for Subscribe call

    Attributes:
        ttl_minutes (int | Unset): TTL of subscription in minutes
    """

    ttl_minutes: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ttl_minutes = self.ttl_minutes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if ttl_minutes is not UNSET:
            field_dict["ttl_minutes"] = ttl_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ttl_minutes = d.pop("ttl_minutes", UNSET)

        subscribe_response = cls(
            ttl_minutes=ttl_minutes,
        )

        return subscribe_response
