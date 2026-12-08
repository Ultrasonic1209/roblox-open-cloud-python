from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.generic_signal_chart import GenericSignalChart


T = TypeVar("T", bound="GenericSignalData")


@_attrs_define
class GenericSignalData:
    """The data definition for generic signal type that is meant to be a flexible signal that can be used for free form
    text signal.

        Attributes:
            name (str | Unset):
            title (str | Unset):
            content (str | Unset):
            charts (list[GenericSignalChart] | Unset):
    """

    name: str | Unset = UNSET
    title: str | Unset = UNSET
    content: str | Unset = UNSET
    charts: list[GenericSignalChart] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        title = self.title

        content = self.content

        charts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.charts, Unset):
            charts = []
            for charts_item_data in self.charts:
                charts_item = charts_item_data.to_dict()
                charts.append(charts_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if title is not UNSET:
            field_dict["title"] = title
        if content is not UNSET:
            field_dict["content"] = content
        if charts is not UNSET:
            field_dict["charts"] = charts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generic_signal_chart import GenericSignalChart  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        title = d.pop("title", UNSET)

        content = d.pop("content", UNSET)

        _charts = d.pop("charts", UNSET)
        charts: list[GenericSignalChart] | Unset = UNSET
        if _charts is not UNSET:
            charts = []
            for charts_item_data in _charts:
                charts_item = GenericSignalChart.from_dict(charts_item_data)

                charts.append(charts_item)

        generic_signal_data = cls(
            name=name,
            title=title,
            content=content,
            charts=charts,
        )

        return generic_signal_data
