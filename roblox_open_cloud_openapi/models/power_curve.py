from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PowerCurve")


@_attrs_define
class PowerCurve:
    """The parameters used to fit a power curve.

    Attributes:
        coefficient (float | Unset):
        exponent (float | Unset):
        r_squared (float | Unset):
        point_count (int | Unset):
    """

    coefficient: float | Unset = UNSET
    exponent: float | Unset = UNSET
    r_squared: float | Unset = UNSET
    point_count: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        coefficient = self.coefficient

        exponent = self.exponent

        r_squared = self.r_squared

        point_count = self.point_count

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if coefficient is not UNSET:
            field_dict["coefficient"] = coefficient
        if exponent is not UNSET:
            field_dict["exponent"] = exponent
        if r_squared is not UNSET:
            field_dict["rSquared"] = r_squared
        if point_count is not UNSET:
            field_dict["pointCount"] = point_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        coefficient = d.pop("coefficient", UNSET)

        exponent = d.pop("exponent", UNSET)

        r_squared = d.pop("rSquared", UNSET)

        point_count = d.pop("pointCount", UNSET)

        power_curve = cls(
            coefficient=coefficient,
            exponent=exponent,
            r_squared=r_squared,
            point_count=point_count,
        )

        return power_curve
