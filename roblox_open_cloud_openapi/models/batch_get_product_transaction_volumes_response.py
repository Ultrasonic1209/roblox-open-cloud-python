from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.product_transaction_volume import ProductTransactionVolume


T = TypeVar("T", bound="BatchGetProductTransactionVolumesResponse")


@_attrs_define
class BatchGetProductTransactionVolumesResponse:
    """Response containing transaction volumes for a batch of products.

    Attributes:
        products_transaction_volumes (list[ProductTransactionVolume]): Transaction volumes per product. Missing products
            are omitted.
    """

    products_transaction_volumes: list[ProductTransactionVolume]

    def to_dict(self) -> dict[str, Any]:
        products_transaction_volumes = []
        for products_transaction_volumes_item_data in self.products_transaction_volumes:
            products_transaction_volumes_item = products_transaction_volumes_item_data.to_dict()
            products_transaction_volumes.append(products_transaction_volumes_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "productsTransactionVolumes": products_transaction_volumes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_transaction_volume import ProductTransactionVolume  # noqa: PLC0415

        d = dict(src_dict)
        products_transaction_volumes = []
        _products_transaction_volumes = d.pop("productsTransactionVolumes")
        for products_transaction_volumes_item_data in _products_transaction_volumes:
            products_transaction_volumes_item = ProductTransactionVolume.from_dict(
                products_transaction_volumes_item_data
            )

            products_transaction_volumes.append(products_transaction_volumes_item)

        batch_get_product_transaction_volumes_response = cls(
            products_transaction_volumes=products_transaction_volumes,
        )

        return batch_get_product_transaction_volumes_response
