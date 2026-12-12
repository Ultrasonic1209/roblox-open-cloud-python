from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_commerce_product_model import CommerceApiModelsCommerceProductModel


T = TypeVar("T", bound="CommerceApiModelsResponsesListCommerceProductsResponse")


@_attrs_define
class CommerceApiModelsResponsesListCommerceProductsResponse:
    """The response model for the ListCommerceProducts operation.

    Attributes:
        commerce_products (list[CommerceApiModelsCommerceProductModel] | None | Unset): The commerce products between
            the previous and next selection cursors.
        previous_cursor (None | str | Unset): The previous selection cursor.
        next_cursor (None | str | Unset): The next selection cursor.
        has_more (bool | Unset): Indicates whether there are more results available.
    """

    commerce_products: list[CommerceApiModelsCommerceProductModel] | None | Unset = UNSET
    previous_cursor: None | str | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    has_more: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        commerce_products: list[dict[str, Any]] | None | Unset
        if isinstance(self.commerce_products, Unset):
            commerce_products = UNSET
        elif isinstance(self.commerce_products, list):
            commerce_products = []
            for commerce_products_type_0_item_data in self.commerce_products:
                commerce_products_type_0_item = commerce_products_type_0_item_data.to_dict()
                commerce_products.append(commerce_products_type_0_item)

        else:
            commerce_products = self.commerce_products

        previous_cursor: None | str | Unset
        if isinstance(self.previous_cursor, Unset):
            previous_cursor = UNSET
        else:
            previous_cursor = self.previous_cursor

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        has_more = self.has_more

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if commerce_products is not UNSET:
            field_dict["commerceProducts"] = commerce_products
        if previous_cursor is not UNSET:
            field_dict["previousCursor"] = previous_cursor
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if has_more is not UNSET:
            field_dict["hasMore"] = has_more

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_commerce_product_model import CommerceApiModelsCommerceProductModel  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_commerce_products(data: object) -> list[CommerceApiModelsCommerceProductModel] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                commerce_products_type_0 = []
                _commerce_products_type_0 = data
                for commerce_products_type_0_item_data in _commerce_products_type_0:
                    commerce_products_type_0_item = CommerceApiModelsCommerceProductModel.from_dict(
                        commerce_products_type_0_item_data
                    )

                    commerce_products_type_0.append(commerce_products_type_0_item)

                return commerce_products_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CommerceApiModelsCommerceProductModel] | None | Unset, data)

        commerce_products = _parse_commerce_products(d.pop("commerceProducts", UNSET))

        def _parse_previous_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_cursor = _parse_previous_cursor(d.pop("previousCursor", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

        has_more = d.pop("hasMore", UNSET)

        commerce_api_models_responses_list_commerce_products_response = cls(
            commerce_products=commerce_products,
            previous_cursor=previous_cursor,
            next_cursor=next_cursor,
            has_more=has_more,
        )

        return commerce_api_models_responses_list_commerce_products_response
