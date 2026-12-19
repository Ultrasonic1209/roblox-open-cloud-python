from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="BatchGetDeveloperProductConfigsRequest")


@_attrs_define
class BatchGetDeveloperProductConfigsRequest:
    """Request body for batch getting developer product configs by product IDs.

    Attributes:
        product_ids (list[int]): The list of product IDs to get the developer product configs for.
    """

    product_ids: list[int]

    def to_dict(self) -> dict[str, Any]:
        product_ids = self.product_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "productIds": product_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_ids = cast(list[int], d.pop("productIds"))

        batch_get_developer_product_configs_request = cls(
            product_ids=product_ids,
        )

        return batch_get_developer_product_configs_request
