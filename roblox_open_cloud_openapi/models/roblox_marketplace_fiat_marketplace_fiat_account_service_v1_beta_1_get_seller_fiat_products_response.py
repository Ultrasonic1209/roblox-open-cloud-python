from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_fiat_product import (
        RobloxMarketplaceFiatSharedV1Beta1FiatProduct,
    )
    from ..models.roblox_marketplace_fiat_shared_v1_beta_1_page_response_info import (
        RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo,
    )


T = TypeVar("T", bound="RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse")


@_attrs_define
class RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse:
    """
    Attributes:
        fiat_products (list[RobloxMarketplaceFiatSharedV1Beta1FiatProduct] | None | Unset):
        page_info (RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset):
    """

    fiat_products: list[RobloxMarketplaceFiatSharedV1Beta1FiatProduct] | None | Unset = UNSET
    page_info: RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        fiat_products: list[dict[str, Any]] | None | Unset
        if isinstance(self.fiat_products, Unset):
            fiat_products = UNSET
        elif isinstance(self.fiat_products, list):
            fiat_products = []
            for fiat_products_type_0_item_data in self.fiat_products:
                fiat_products_type_0_item = fiat_products_type_0_item_data.to_dict()
                fiat_products.append(fiat_products_type_0_item)

        else:
            fiat_products = self.fiat_products

        page_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.page_info, Unset):
            page_info = self.page_info.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if fiat_products is not UNSET:
            field_dict["fiatProducts"] = fiat_products
        if page_info is not UNSET:
            field_dict["pageInfo"] = page_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_fiat_product import (
            RobloxMarketplaceFiatSharedV1Beta1FiatProduct,  # noqa: PLC0415
        )
        from ..models.roblox_marketplace_fiat_shared_v1_beta_1_page_response_info import (
            RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_fiat_products(data: object) -> list[RobloxMarketplaceFiatSharedV1Beta1FiatProduct] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fiat_products_type_0 = []
                _fiat_products_type_0 = data
                for fiat_products_type_0_item_data in _fiat_products_type_0:
                    fiat_products_type_0_item = RobloxMarketplaceFiatSharedV1Beta1FiatProduct.from_dict(
                        fiat_products_type_0_item_data
                    )

                    fiat_products_type_0.append(fiat_products_type_0_item)

                return fiat_products_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RobloxMarketplaceFiatSharedV1Beta1FiatProduct] | None | Unset, data)

        fiat_products = _parse_fiat_products(d.pop("fiatProducts", UNSET))

        _page_info = d.pop("pageInfo", UNSET)
        page_info: RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo | Unset
        if isinstance(_page_info, Unset):
            page_info = UNSET
        else:
            page_info = RobloxMarketplaceFiatSharedV1Beta1PageResponseInfo.from_dict(_page_info)

        roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_fiat_products_response = cls(
            fiat_products=fiat_products,
            page_info=page_info,
        )

        return roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_fiat_products_response
