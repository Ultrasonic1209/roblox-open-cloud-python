from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.developer_product_config_v2 import DeveloperProductConfigV2


T = TypeVar("T", bound="BatchGetDeveloperProductConfigsResponse")


@_attrs_define
class BatchGetDeveloperProductConfigsResponse:
    """Response body for batch getting developer product configs by product IDs.

    Attributes:
        developer_products (list[DeveloperProductConfigV2]): The list of developer product configs.
    """

    developer_products: list[DeveloperProductConfigV2]

    def to_dict(self) -> dict[str, Any]:
        developer_products = []
        for developer_products_item_data in self.developer_products:
            developer_products_item = developer_products_item_data.to_dict()
            developer_products.append(developer_products_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "developerProducts": developer_products,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_product_config_v2 import DeveloperProductConfigV2  # noqa: PLC0415

        d = dict(src_dict)
        developer_products = []
        _developer_products = d.pop("developerProducts")
        for developer_products_item_data in _developer_products:
            developer_products_item = DeveloperProductConfigV2.from_dict(developer_products_item_data)

            developer_products.append(developer_products_item)

        batch_get_developer_product_configs_response = cls(
            developer_products=developer_products,
        )

        return batch_get_developer_product_configs_response
