from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.recommendation_type import RecommendationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feature_attributes import FeatureAttributes


T = TypeVar("T", bound="Recommendation")


@_attrs_define
class Recommendation:
    """Represents an action that we recommend for the creator as an insight.

    Attributes:
        recommendation_type (RecommendationType | Unset): Types of recommendations to show to the creator.
        attributes (FeatureAttributes | Unset): A list of feature attributes.
    """

    recommendation_type: RecommendationType | Unset = UNSET
    attributes: FeatureAttributes | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        recommendation_type: str | Unset = UNSET
        if not isinstance(self.recommendation_type, Unset):
            recommendation_type = self.recommendation_type.value

        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if recommendation_type is not UNSET:
            field_dict["recommendationType"] = recommendation_type
        if attributes is not UNSET:
            field_dict["attributes"] = attributes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.feature_attributes import FeatureAttributes  # noqa: PLC0415

        d = dict(src_dict)
        _recommendation_type = d.pop("recommendationType", UNSET)
        recommendation_type: RecommendationType | Unset
        if isinstance(_recommendation_type, Unset):
            recommendation_type = UNSET
        else:
            recommendation_type = RecommendationType(_recommendation_type)

        _attributes = d.pop("attributes", UNSET)
        attributes: FeatureAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = FeatureAttributes.from_dict(_attributes)

        recommendation = cls(
            recommendation_type=recommendation_type,
            attributes=attributes,
        )

        return recommendation
