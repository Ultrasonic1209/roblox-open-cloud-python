from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="FunnelProgress")


@_attrs_define
class FunnelProgress:
    """Largest step reached for one funnel during a play session.

    Attributes:
        funnel_name (str | Unset): Funnel name.
        step (int | Unset): Largest step observed for
            UniverseSessionMetadataService.PlaySessions.FunnelProgress.FunnelName.
        step_name (None | str | Unset): Name of UniverseSessionMetadataService.PlaySessions.FunnelProgress.Step. Null
            when the indexed entry has no step name, including
            sessions written before step names were stored.
    """

    funnel_name: str | Unset = UNSET
    step: int | Unset = UNSET
    step_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        funnel_name = self.funnel_name

        step = self.step

        step_name: None | str | Unset
        if isinstance(self.step_name, Unset):
            step_name = UNSET
        else:
            step_name = self.step_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if funnel_name is not UNSET:
            field_dict["funnelName"] = funnel_name
        if step is not UNSET:
            field_dict["step"] = step
        if step_name is not UNSET:
            field_dict["stepName"] = step_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        funnel_name = d.pop("funnelName", UNSET)

        step = d.pop("step", UNSET)

        def _parse_step_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        step_name = _parse_step_name(d.pop("stepName", UNSET))

        funnel_progress = cls(
            funnel_name=funnel_name,
            step=step,
            step_name=step_name,
        )

        return funnel_progress
