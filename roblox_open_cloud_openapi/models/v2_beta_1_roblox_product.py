from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_iarc_product import V2Beta1IarcProduct


T = TypeVar("T", bound="V2Beta1RobloxProduct")


@_attrs_define
class V2Beta1RobloxProduct:
    """
    Attributes:
        product_id (str | Unset):
        cert_id (str | Unset):
        relevant_descriptors (list[str] | Unset):
        iarc_product (V2Beta1IarcProduct | Unset):
    """

    product_id: str | Unset = UNSET
    cert_id: str | Unset = UNSET
    relevant_descriptors: list[str] | Unset = UNSET
    iarc_product: V2Beta1IarcProduct | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        product_id = self.product_id

        cert_id = self.cert_id

        relevant_descriptors: list[str] | Unset = UNSET
        if not isinstance(self.relevant_descriptors, Unset):
            relevant_descriptors = self.relevant_descriptors

        iarc_product: dict[str, Any] | Unset = UNSET
        if not isinstance(self.iarc_product, Unset):
            iarc_product = self.iarc_product.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if cert_id is not UNSET:
            field_dict["certId"] = cert_id
        if relevant_descriptors is not UNSET:
            field_dict["relevantDescriptors"] = relevant_descriptors
        if iarc_product is not UNSET:
            field_dict["iarcProduct"] = iarc_product

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_iarc_product import V2Beta1IarcProduct  # noqa: PLC0415

        d = dict(src_dict)
        product_id = d.pop("productId", UNSET)

        cert_id = d.pop("certId", UNSET)

        relevant_descriptors = cast(list[str], d.pop("relevantDescriptors", UNSET))

        _iarc_product = d.pop("iarcProduct", UNSET)
        iarc_product: V2Beta1IarcProduct | Unset
        if isinstance(_iarc_product, Unset):
            iarc_product = UNSET
        else:
            iarc_product = V2Beta1IarcProduct.from_dict(_iarc_product)

        v2_beta_1_roblox_product = cls(
            product_id=product_id,
            cert_id=cert_id,
            relevant_descriptors=relevant_descriptors,
            iarc_product=iarc_product,
        )

        return v2_beta_1_roblox_product
