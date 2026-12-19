from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1Money")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1Money:
    """
    Attributes:
        currency_code (None | str | Unset):
        units (int | Unset):
        nanos (int | Unset):
    """

    currency_code: None | str | Unset = UNSET
    units: int | Unset = UNSET
    nanos: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        currency_code: None | str | Unset
        if isinstance(self.currency_code, Unset):
            currency_code = UNSET
        else:
            currency_code = self.currency_code

        units = self.units

        nanos = self.nanos

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if units is not UNSET:
            field_dict["units"] = units
        if nanos is not UNSET:
            field_dict["nanos"] = nanos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_currency_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency_code = _parse_currency_code(d.pop("currencyCode", UNSET))

        units = d.pop("units", UNSET)

        nanos = d.pop("nanos", UNSET)

        roblox_paid_access_fiat_paid_access_service_v1_money = cls(
            currency_code=currency_code,
            units=units,
            nanos=nanos,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_money
