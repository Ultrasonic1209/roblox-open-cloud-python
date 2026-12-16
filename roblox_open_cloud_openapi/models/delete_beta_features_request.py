from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeleteBetaFeaturesRequest")


@_attrs_define
class DeleteBetaFeaturesRequest:
    """Request model for Delete Beta Features endpoint

    Attributes:
        beta_features (list[str]): Gets or Sets the betaFeatures Property - list of feature names to delete
    """

    beta_features: list[str]

    def to_dict(self) -> dict[str, Any]:
        beta_features = self.beta_features

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "betaFeatures": beta_features,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        beta_features = cast(list[str], d.pop("betaFeatures"))

        delete_beta_features_request = cls(
            beta_features=beta_features,
        )

        return delete_beta_features_request
