from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.insight import Insight


T = TypeVar("T", bound="GetInsightResponse")


@_attrs_define
class GetInsightResponse:
    """The response message for GetInsight.

    Attributes:
        insight (Insight | Unset): The message that represents a single insight.
    """

    insight: Insight | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        insight: dict[str, Any] | Unset = UNSET
        if not isinstance(self.insight, Unset):
            insight = self.insight.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if insight is not UNSET:
            field_dict["insight"] = insight

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.insight import Insight  # noqa: PLC0415

        d = dict(src_dict)
        _insight = d.pop("insight", UNSET)
        insight: Insight | Unset
        if isinstance(_insight, Unset):
            insight = UNSET
        else:
            insight = Insight.from_dict(_insight)

        get_insight_response = cls(
            insight=insight,
        )

        return get_insight_response
