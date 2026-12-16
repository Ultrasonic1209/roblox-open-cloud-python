from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateBetaFeatureRequest")


@_attrs_define
class UpdateBetaFeatureRequest:
    """Request model for Update Beta Feature endpoint

    Attributes:
        feature_name (str): Gets or Sets the FeatureName Property
        date (None | str | Unset): Gets or Sets the Date Property
        enabled (bool | None | Unset): Gets or Sets the Enabled Property
        carryover (bool | None | Unset): Gets or Sets the Carryover Property
        optout (int | None | Unset): Gets or Sets the Optout Property
    """

    feature_name: str
    date: None | str | Unset = UNSET
    enabled: bool | None | Unset = UNSET
    carryover: bool | None | Unset = UNSET
    optout: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        feature_name = self.feature_name

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        else:
            date = self.date

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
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
            }
        )
        if date is not UNSET:
            field_dict["Date"] = date
        if enabled is not UNSET:
            field_dict["Enabled"] = enabled
        if carryover is not UNSET:
            field_dict["Carryover"] = carryover
        if optout is not UNSET:
            field_dict["Optout"] = optout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        feature_name = d.pop("FeatureName")

        def _parse_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date = _parse_date(d.pop("Date", UNSET))

        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("Enabled", UNSET))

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

        update_beta_feature_request = cls(
            feature_name=feature_name,
            date=date,
            enabled=enabled,
            carryover=carryover,
            optout=optout,
        )

        return update_beta_feature_request
