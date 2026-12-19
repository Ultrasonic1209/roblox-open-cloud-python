from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetSalesLimitInfoResponse")


@_attrs_define
class GetSalesLimitInfoResponse:
    """Sales limit info response model.

    Attributes:
        sales_limit (int):
        has_limit_been_reached (bool):
    """

    sales_limit: int
    has_limit_been_reached: bool

    def to_dict(self) -> dict[str, Any]:
        sales_limit = self.sales_limit

        has_limit_been_reached = self.has_limit_been_reached

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "salesLimit": sales_limit,
                "hasLimitBeenReached": has_limit_been_reached,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sales_limit = d.pop("salesLimit")

        has_limit_been_reached = d.pop("hasLimitBeenReached")

        get_sales_limit_info_response = cls(
            sales_limit=sales_limit,
            has_limit_been_reached=has_limit_been_reached,
        )

        return get_sales_limit_info_response
