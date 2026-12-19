from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.product_reference import ProductReference


T = TypeVar("T", bound="BatchGetProductTransactionVolumesRequest")


@_attrs_define
class BatchGetProductTransactionVolumesRequest:
    """Request to retrieve transaction volumes for a batch of products.

    Attributes:
        products (list[ProductReference]): Products to retrieve transaction volumes for.
    """

    products: list[ProductReference]

    def to_dict(self) -> dict[str, Any]:
        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "products": products,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_reference import ProductReference  # noqa: PLC0415

        d = dict(src_dict)
        products = []
        _products = d.pop("products")
        for products_item_data in _products:
            products_item = ProductReference.from_dict(products_item_data)

            products.append(products_item)

        batch_get_product_transaction_volumes_request = cls(
            products=products,
        )

        return batch_get_product_transaction_volumes_request
