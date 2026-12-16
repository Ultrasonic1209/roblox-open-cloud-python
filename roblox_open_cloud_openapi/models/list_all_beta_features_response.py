from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.beta_feature_dto import BetaFeatureDto


T = TypeVar("T", bound="ListAllBetaFeaturesResponse")


@_attrs_define
class ListAllBetaFeaturesResponse:
    """
    Attributes:
        beta_features (list[BetaFeatureDto]): Gets or Sets the betaFeatures Property
        cursor (None | str | Unset): Gets or Sets the cursor Property
    """

    beta_features: list[BetaFeatureDto]
    cursor: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        beta_features = []
        for beta_features_item_data in self.beta_features:
            beta_features_item = beta_features_item_data.to_dict()
            beta_features.append(beta_features_item)

        cursor: None | str | Unset
        if isinstance(self.cursor, Unset):
            cursor = UNSET
        else:
            cursor = self.cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "betaFeatures": beta_features,
            }
        )
        if cursor is not UNSET:
            field_dict["cursor"] = cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.beta_feature_dto import BetaFeatureDto  # noqa: PLC0415

        d = dict(src_dict)
        beta_features = []
        _beta_features = d.pop("betaFeatures")
        for beta_features_item_data in _beta_features:
            beta_features_item = BetaFeatureDto.from_dict(beta_features_item_data)

            beta_features.append(beta_features_item)

        def _parse_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cursor = _parse_cursor(d.pop("cursor", UNSET))

        list_all_beta_features_response = cls(
            beta_features=beta_features,
            cursor=cursor,
        )

        return list_all_beta_features_response
