from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.commerce_common_enums_merchant_purchase_error_code import CommerceCommonEnumsMerchantPurchaseErrorCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="CommerceApiModelsResponsesMerchantErrorAttribute")


@_attrs_define
class CommerceApiModelsResponsesMerchantErrorAttribute:
    """Merchant error attributes with detailed error info.

    Attributes:
        error_code (CommerceCommonEnumsMerchantPurchaseErrorCode | Unset):
        error_resolution_url (None | str | Unset): Help link for the specific error returned from merchant API.
            Such as link to set up payment method, etc.
    """

    error_code: CommerceCommonEnumsMerchantPurchaseErrorCode | Unset = UNSET
    error_resolution_url: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        error_code: int | Unset = UNSET
        if not isinstance(self.error_code, Unset):
            error_code = self.error_code.value

        error_resolution_url: None | str | Unset
        if isinstance(self.error_resolution_url, Unset):
            error_resolution_url = UNSET
        else:
            error_resolution_url = self.error_resolution_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if error_resolution_url is not UNSET:
            field_dict["errorResolutionUrl"] = error_resolution_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _error_code = d.pop("errorCode", UNSET)
        error_code: CommerceCommonEnumsMerchantPurchaseErrorCode | Unset
        if isinstance(_error_code, Unset):
            error_code = UNSET
        else:
            error_code = CommerceCommonEnumsMerchantPurchaseErrorCode(_error_code)

        def _parse_error_resolution_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_resolution_url = _parse_error_resolution_url(d.pop("errorResolutionUrl", UNSET))

        commerce_api_models_responses_merchant_error_attribute = cls(
            error_code=error_code,
            error_resolution_url=error_resolution_url,
        )

        return commerce_api_models_responses_merchant_error_attribute
