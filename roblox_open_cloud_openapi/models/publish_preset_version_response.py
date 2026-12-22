from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishPresetVersionResponse")


@_attrs_define
class PublishPresetVersionResponse:
    """PublishPresetVersionResponse reports the status after initiating publish for a draft version.

    Attributes:
        status (None | str | Unset):
        remaining_publishes (int | Unset): Remaining submissions in the current publish quota window, shared by the
            universe.
            Absent when limiting is disabled, the caller bypasses it, or usage is unavailable.
        has_remaining_publishes (bool | Unset): Gets whether the "remaining_publishes" field is set
    """

    status: None | str | Unset = UNSET
    remaining_publishes: int | Unset = UNSET
    has_remaining_publishes: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        remaining_publishes = self.remaining_publishes

        has_remaining_publishes = self.has_remaining_publishes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if remaining_publishes is not UNSET:
            field_dict["remainingPublishes"] = remaining_publishes
        if has_remaining_publishes is not UNSET:
            field_dict["hasRemainingPublishes"] = has_remaining_publishes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        remaining_publishes = d.pop("remainingPublishes", UNSET)

        has_remaining_publishes = d.pop("hasRemainingPublishes", UNSET)

        publish_preset_version_response = cls(
            status=status,
            remaining_publishes=remaining_publishes,
            has_remaining_publishes=has_remaining_publishes,
        )

        return publish_preset_version_response
