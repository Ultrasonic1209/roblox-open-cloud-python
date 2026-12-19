from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_paid_access_fiat_paid_access_service_v1_fiat_paid_access_product import (
        RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct,
    )


T = TypeVar("T", bound="RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse")


@_attrs_define
class RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse:
    """
    Attributes:
        products (list[RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct] | None | Unset):
        next_cursor (None | str | Unset):
        previous_cursor (None | str | Unset):
        has_more (bool | Unset):
    """

    products: list[RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct] | None | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    previous_cursor: None | str | Unset = UNSET
    has_more: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        products: list[dict[str, Any]] | None | Unset
        if isinstance(self.products, Unset):
            products = UNSET
        elif isinstance(self.products, list):
            products = []
            for products_type_0_item_data in self.products:
                products_type_0_item = products_type_0_item_data.to_dict()
                products.append(products_type_0_item)

        else:
            products = self.products

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        previous_cursor: None | str | Unset
        if isinstance(self.previous_cursor, Unset):
            previous_cursor = UNSET
        else:
            previous_cursor = self.previous_cursor

        has_more = self.has_more

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if products is not UNSET:
            field_dict["products"] = products
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if previous_cursor is not UNSET:
            field_dict["previousCursor"] = previous_cursor
        if has_more is not UNSET:
            field_dict["hasMore"] = has_more

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_paid_access_fiat_paid_access_service_v1_fiat_paid_access_product import (
            RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_products(
            data: object,
        ) -> list[RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                products_type_0 = []
                _products_type_0 = data
                for products_type_0_item_data in _products_type_0:
                    products_type_0_item = RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct.from_dict(
                        products_type_0_item_data
                    )

                    products_type_0.append(products_type_0_item)

                return products_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RobloxPaidAccessFiatPaidAccessServiceV1FiatPaidAccessProduct] | None | Unset, data)

        products = _parse_products(d.pop("products", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

        def _parse_previous_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_cursor = _parse_previous_cursor(d.pop("previousCursor", UNSET))

        has_more = d.pop("hasMore", UNSET)

        roblox_paid_access_fiat_paid_access_service_v1_get_products_by_seller_response = cls(
            products=products,
            next_cursor=next_cursor,
            previous_cursor=previous_cursor,
            has_more=has_more,
        )

        return roblox_paid_access_fiat_paid_access_service_v1_get_products_by_seller_response
