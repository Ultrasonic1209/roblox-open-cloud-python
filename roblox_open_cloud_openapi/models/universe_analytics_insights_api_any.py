from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.value import Value


T = TypeVar("T", bound="UniverseAnalyticsInsightsApiAny")


@_attrs_define
class UniverseAnalyticsInsightsApiAny:
    """
    Attributes:
        type_ (str):
    """

    type_: str
    additional_properties: dict[str, Value] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        field_dict.update(
            {
                "@type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.value import Value  # noqa: PLC0415

        d = dict(src_dict)
        type_ = d.pop("@type")

        universe_analytics_insights_api_any = cls(
            type_=type_,
        )

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = Value.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        universe_analytics_insights_api_any.additional_properties = additional_properties
        return universe_analytics_insights_api_any

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Value:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Value) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
