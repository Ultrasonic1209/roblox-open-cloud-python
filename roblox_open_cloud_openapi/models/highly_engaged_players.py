from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.highly_engaged_players_status_enum import HighlyEngagedPlayersStatusEnum
from ..models.threshold_bar_color_enum import ThresholdBarColorEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="HighlyEngagedPlayers")


@_attrs_define
class HighlyEngagedPlayers:
    """
    Attributes:
        status (HighlyEngagedPlayersStatusEnum):
        engaged_players_count (int):
        threshold_trigger (int):
        threshold_reset (int):
        threshold_bar_color (ThresholdBarColorEnum):
        updated_at (datetime.datetime | None | Unset):
        grace_deadline (datetime.datetime | None | Unset):
    """

    status: HighlyEngagedPlayersStatusEnum
    engaged_players_count: int
    threshold_trigger: int
    threshold_reset: int
    threshold_bar_color: ThresholdBarColorEnum
    updated_at: datetime.datetime | None | Unset = UNSET
    grace_deadline: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        engaged_players_count = self.engaged_players_count

        threshold_trigger = self.threshold_trigger

        threshold_reset = self.threshold_reset

        threshold_bar_color = self.threshold_bar_color.value

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        grace_deadline: None | str | Unset
        if isinstance(self.grace_deadline, Unset):
            grace_deadline = UNSET
        elif isinstance(self.grace_deadline, datetime.datetime):
            grace_deadline = self.grace_deadline.isoformat()
        else:
            grace_deadline = self.grace_deadline

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "engagedPlayersCount": engaged_players_count,
                "thresholdTrigger": threshold_trigger,
                "thresholdReset": threshold_reset,
                "thresholdBarColor": threshold_bar_color,
            }
        )
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if grace_deadline is not UNSET:
            field_dict["graceDeadline"] = grace_deadline

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = HighlyEngagedPlayersStatusEnum(d.pop("status"))

        engaged_players_count = d.pop("engagedPlayersCount")

        threshold_trigger = d.pop("thresholdTrigger")

        threshold_reset = d.pop("thresholdReset")

        threshold_bar_color = ThresholdBarColorEnum(d.pop("thresholdBarColor"))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))

        def _parse_grace_deadline(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                grace_deadline_type_0 = datetime.datetime.fromisoformat(data)

                return grace_deadline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        grace_deadline = _parse_grace_deadline(d.pop("graceDeadline", UNSET))

        highly_engaged_players = cls(
            status=status,
            engaged_players_count=engaged_players_count,
            threshold_trigger=threshold_trigger,
            threshold_reset=threshold_reset,
            threshold_bar_color=threshold_bar_color,
            updated_at=updated_at,
            grace_deadline=grace_deadline,
        )

        return highly_engaged_players
