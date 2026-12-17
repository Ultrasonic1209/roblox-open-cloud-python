from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_marketplace_fiat_shared_v1_beta_1_product_type import RobloxMarketplaceFiatSharedV1Beta1ProductType
from ..models.roblox_payments_shared_v1_product_namespace import RobloxPaymentsSharedV1ProductNamespace
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1FiatProductKey")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1FiatProductKey:
    """
    Attributes:
        product_namespace (RobloxPaymentsSharedV1ProductNamespace | Unset):
        product_type (RobloxMarketplaceFiatSharedV1Beta1ProductType | Unset):
        product_target_id (None | str | Unset):
    """

    product_namespace: RobloxPaymentsSharedV1ProductNamespace | Unset = UNSET
    product_type: RobloxMarketplaceFiatSharedV1Beta1ProductType | Unset = UNSET
    product_target_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        product_namespace: str | Unset = UNSET
        if not isinstance(self.product_namespace, Unset):
            product_namespace = self.product_namespace.value

        product_type: str | Unset = UNSET
        if not isinstance(self.product_type, Unset):
            product_type = self.product_type.value

        product_target_id: None | str | Unset
        if isinstance(self.product_target_id, Unset):
            product_target_id = UNSET
        else:
            product_target_id = self.product_target_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if product_namespace is not UNSET:
            field_dict["productNamespace"] = product_namespace
        if product_type is not UNSET:
            field_dict["productType"] = product_type
        if product_target_id is not UNSET:
            field_dict["productTargetId"] = product_target_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _product_namespace = d.pop("productNamespace", UNSET)
        product_namespace: RobloxPaymentsSharedV1ProductNamespace | Unset
        if isinstance(_product_namespace, Unset):
            product_namespace = UNSET
        else:
            product_namespace = RobloxPaymentsSharedV1ProductNamespace(_product_namespace)

        _product_type = d.pop("productType", UNSET)
        product_type: RobloxMarketplaceFiatSharedV1Beta1ProductType | Unset
        if isinstance(_product_type, Unset):
            product_type = UNSET
        else:
            product_type = RobloxMarketplaceFiatSharedV1Beta1ProductType(_product_type)

        def _parse_product_target_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_target_id = _parse_product_target_id(d.pop("productTargetId", UNSET))

        roblox_marketplace_fiat_shared_v1_beta_1_fiat_product_key = cls(
            product_namespace=product_namespace,
            product_type=product_type,
            product_target_id=product_target_id,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_fiat_product_key
