from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CommerceApiModelsResponsesUpdateCommerceProductResponse")


@_attrs_define
class CommerceApiModelsResponsesUpdateCommerceProductResponse:
    """The response model for the UpdateCommerceProductStatus operation."""

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        commerce_api_models_responses_update_commerce_product_response = cls()

        return commerce_api_models_responses_update_commerce_product_response
