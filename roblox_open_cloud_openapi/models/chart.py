from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chart_context import ChartContext


T = TypeVar("T", bound="Chart")


@_attrs_define
class Chart:
    """This represents a chart that will be displayed in the frontend.

    Attributes:
        key (str | Unset): The key used to render a chart:
            https://github.rbx.com/Roblox/creator-dashboard/blob/master/apps/creator-hub/modules/experience-analytics-
            shared/constants/RAQIV2PredefinedChartKey.ts
        context (ChartContext | Unset): Represents the override for the evidence.
    """

    key: str | Unset = UNSET
    context: ChartContext | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.context, Unset):
            context = self.context.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if context is not UNSET:
            field_dict["context"] = context

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chart_context import ChartContext  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key", UNSET)

        _context = d.pop("context", UNSET)
        context: ChartContext | Unset
        if isinstance(_context, Unset):
            context = UNSET
        else:
            context = ChartContext.from_dict(_context)

        chart = cls(
            key=key,
            context=context,
        )

        return chart
