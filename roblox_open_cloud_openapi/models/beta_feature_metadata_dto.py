from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="BetaFeatureMetadataDto")


@_attrs_define
class BetaFeatureMetadataDto:
    """Dto object for the Beta Features Metadata type

    Attributes:
        beta_features_enrolled (bool): Gets or Sets the BetaFeaturesEnrolled Property
    """

    beta_features_enrolled: bool

    def to_dict(self) -> dict[str, Any]:
        beta_features_enrolled = self.beta_features_enrolled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "BetaFeaturesEnrolled": beta_features_enrolled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        beta_features_enrolled = d.pop("BetaFeaturesEnrolled")

        beta_feature_metadata_dto = cls(
            beta_features_enrolled=beta_features_enrolled,
        )

        return beta_feature_metadata_dto
