from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateBetaFeatureRequest")


@_attrs_define
class CreateBetaFeatureRequest:
    """Request model for Create Beta Feature endpoint

    Attributes:
        feature_name (str): Gets or Sets the FeatureName Property
        date (str): Gets or Sets the Date Property
        enabled (bool): Gets or Sets the Enabled Property
        carryover (bool | None | Unset): Gets or Sets the Carryover Property
        optout (int | None | Unset): Gets or Sets the Optout Property
    """

    feature_name: str
    date: str
    enabled: bool
    carryover: bool | None | Unset = UNSET
    optout: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        feature_name = self.feature_name

        date = self.date

        enabled = self.enabled

        carryover: bool | None | Unset
        if isinstance(self.carryover, Unset):
            carryover = UNSET
        else:
            carryover = self.carryover

        optout: int | None | Unset
        if isinstance(self.optout, Unset):
            optout = UNSET
        else:
            optout = self.optout

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "FeatureName": feature_name,
                "Date": date,
                "Enabled": enabled,
            }
        )
        if carryover is not UNSET:
            field_dict["Carryover"] = carryover
        if optout is not UNSET:
            field_dict["Optout"] = optout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        feature_name = d.pop("FeatureName")

        date = d.pop("Date")

        enabled = d.pop("Enabled")

        def _parse_carryover(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        carryover = _parse_carryover(d.pop("Carryover", UNSET))

        def _parse_optout(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        optout = _parse_optout(d.pop("Optout", UNSET))

        create_beta_feature_request = cls(
            feature_name=feature_name,
            date=date,
            enabled=enabled,
            carryover=carryover,
            optout=optout,
        )

        return create_beta_feature_request
