from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.raqi_query import RaqiQuery


T = TypeVar("T", bound="GenericSignalChart")


@_attrs_define
class GenericSignalChart:
    """The data definition that represents a chart associated with GenericSignalData.

    Attributes:
        query (RaqiQuery | Unset):
    """

    query: RaqiQuery | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        query: dict[str, Any] | Unset = UNSET
        if not isinstance(self.query, Unset):
            query = self.query.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if query is not UNSET:
            field_dict["query"] = query

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.raqi_query import RaqiQuery  # noqa: PLC0415

        d = dict(src_dict)
        _query = d.pop("query", UNSET)
        query: RaqiQuery | Unset
        if isinstance(_query, Unset):
            query = UNSET
        else:
            query = RaqiQuery.from_dict(_query)

        generic_signal_chart = cls(
            query=query,
        )

        return generic_signal_chart
