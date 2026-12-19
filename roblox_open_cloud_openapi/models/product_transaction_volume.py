from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.product_type import ProductType

T = TypeVar("T", bound="ProductTransactionVolume")


@_attrs_define
class ProductTransactionVolume:
    """Product transaction volume over the last 30 days.

    Attributes:
        product_type (ProductType): Represents the product type for products
            that can be included in the experiment.
        product_identifier (str): Canonical product ID within the namespace.
        transaction_volume_last_30_days (int): Number of transactions in the last 30 days.
    """

    product_type: ProductType
    product_identifier: str
    transaction_volume_last_30_days: int

    def to_dict(self) -> dict[str, Any]:
        product_type = self.product_type.value

        product_identifier = self.product_identifier

        transaction_volume_last_30_days = self.transaction_volume_last_30_days

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "productType": product_type,
                "productIdentifier": product_identifier,
                "transactionVolumeLast30Days": transaction_volume_last_30_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_type = ProductType(d.pop("productType"))

        product_identifier = d.pop("productIdentifier")

        transaction_volume_last_30_days = d.pop("transactionVolumeLast30Days")

        product_transaction_volume = cls(
            product_type=product_type,
            product_identifier=product_identifier,
            transaction_volume_last_30_days=transaction_volume_last_30_days,
        )

        return product_transaction_volume
