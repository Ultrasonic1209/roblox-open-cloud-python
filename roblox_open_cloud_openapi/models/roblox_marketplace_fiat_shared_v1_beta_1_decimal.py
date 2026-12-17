from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1Decimal")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1Decimal:
    """
    Attributes:
        significand (int | Unset):
        exponent (int | Unset):
    """

    significand: int | Unset = UNSET
    exponent: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        significand = self.significand

        exponent = self.exponent

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if significand is not UNSET:
            field_dict["significand"] = significand
        if exponent is not UNSET:
            field_dict["exponent"] = exponent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        significand = d.pop("significand", UNSET)

        exponent = d.pop("exponent", UNSET)

        roblox_marketplace_fiat_shared_v1_beta_1_decimal = cls(
            significand=significand,
            exponent=exponent,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_decimal
