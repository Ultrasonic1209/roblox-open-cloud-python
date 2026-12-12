from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_commerce_product_model import CommerceApiModelsCommerceProductModel


T = TypeVar("T", bound="CommerceApiModelsResponsesCreateCommerceProductResponse")


@_attrs_define
class CommerceApiModelsResponsesCreateCommerceProductResponse:
    """The response model for the CreateCommerceProduct operation.

    Attributes:
        commerce_product (CommerceApiModelsCommerceProductModel | None | Unset): The commerce product that was created.
    """

    commerce_product: CommerceApiModelsCommerceProductModel | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.commerce_api_models_commerce_product_model import CommerceApiModelsCommerceProductModel  # noqa: PLC0415

        commerce_product: dict[str, Any] | None | Unset
        if isinstance(self.commerce_product, Unset):
            commerce_product = UNSET
        elif isinstance(self.commerce_product, CommerceApiModelsCommerceProductModel):
            commerce_product = self.commerce_product.to_dict()
        else:
            commerce_product = self.commerce_product

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if commerce_product is not UNSET:
            field_dict["commerceProduct"] = commerce_product

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_commerce_product_model import CommerceApiModelsCommerceProductModel  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_commerce_product(data: object) -> CommerceApiModelsCommerceProductModel | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                commerce_product_type_1 = CommerceApiModelsCommerceProductModel.from_dict(data)

                return commerce_product_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceApiModelsCommerceProductModel | None | Unset, data)

        commerce_product = _parse_commerce_product(d.pop("commerceProduct", UNSET))

        commerce_api_models_responses_create_commerce_product_response = cls(
            commerce_product=commerce_product,
        )

        return commerce_api_models_responses_create_commerce_product_response
