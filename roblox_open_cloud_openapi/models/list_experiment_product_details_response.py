from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.experiment_product_detail import ExperimentProductDetail


T = TypeVar("T", bound="ListExperimentProductDetailsResponse")


@_attrs_define
class ListExperimentProductDetailsResponse:
    """Response containing fully hydrated product details for an experiment.

    Attributes:
        products (list[ExperimentProductDetail]): Array of
            PriceExperimentationApi.Models.Objects.V2.ExperimentProductDetail for the given experiment.
        next_page_token (None | str): Token to retrieve the next page of results.
            <remarks>
            If the last page of results is returned, the token will be null.
            </remarks>
    """

    products: list[ExperimentProductDetail]
    next_page_token: None | str

    def to_dict(self) -> dict[str, Any]:
        products = []
        for products_item_data in self.products:
            products_item = products_item_data.to_dict()
            products.append(products_item)

        next_page_token: None | str
        next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "products": products,
                "nextPageToken": next_page_token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experiment_product_detail import ExperimentProductDetail  # noqa: PLC0415

        d = dict(src_dict)
        products = []
        _products = d.pop("products")
        for products_item_data in _products:
            products_item = ExperimentProductDetail.from_dict(products_item_data)

            products.append(products_item)

        def _parse_next_page_token(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken"))

        list_experiment_product_details_response = cls(
            products=products,
            next_page_token=next_page_token,
        )

        return list_experiment_product_details_response
