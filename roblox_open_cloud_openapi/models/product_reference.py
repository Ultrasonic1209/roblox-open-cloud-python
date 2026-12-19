from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.product_type import ProductType

T = TypeVar("T", bound="ProductReference")


@_attrs_define
class ProductReference:
    """Identifies a product within its product type.

    Attributes:
        product_type (ProductType): Represents the product type for products
            that can be included in the experiment.
        product_identifier (str): Canonical product ID within the namespace.
    """

    product_type: ProductType
    product_identifier: str

    def to_dict(self) -> dict[str, Any]:
        product_type = self.product_type.value

        product_identifier = self.product_identifier

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "productType": product_type,
                "productIdentifier": product_identifier,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_type = ProductType(d.pop("productType"))

        product_identifier = d.pop("productIdentifier")

        product_reference = cls(
            product_type=product_type,
            product_identifier=product_identifier,
        )

        return product_reference
