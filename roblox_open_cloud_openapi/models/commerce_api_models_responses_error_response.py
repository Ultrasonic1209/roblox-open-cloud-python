from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.commerce_api_models_enums_failure_reason import CommerceApiModelsEnumsFailureReason
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_responses_merchant_purchase_error import (
        CommerceApiModelsResponsesMerchantPurchaseError,
    )


T = TypeVar("T", bound="CommerceApiModelsResponsesErrorResponse")


@_attrs_define
class CommerceApiModelsResponsesErrorResponse:
    """This is the base class for all custom Exceptions that are thrown in this API.

    Attributes:
        error_message (None | str | Unset): The human readable error message.
        failure_reason (CommerceApiModelsEnumsFailureReason | None | Unset): The FailureReason for the exception. This
            should be used by the frontend for translations.
        merchant_purchase_error (CommerceApiModelsResponsesMerchantPurchaseError | None | Unset): If necessary, server
            can include additional info about the errors to provide more context to the client.
    """

    error_message: None | str | Unset = UNSET
    failure_reason: CommerceApiModelsEnumsFailureReason | None | Unset = UNSET
    merchant_purchase_error: CommerceApiModelsResponsesMerchantPurchaseError | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.commerce_api_models_responses_merchant_purchase_error import (
            CommerceApiModelsResponsesMerchantPurchaseError,  # noqa: PLC0415
        )

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        failure_reason: int | None | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        elif isinstance(self.failure_reason, CommerceApiModelsEnumsFailureReason):
            failure_reason = self.failure_reason.value
        else:
            failure_reason = self.failure_reason

        merchant_purchase_error: dict[str, Any] | None | Unset
        if isinstance(self.merchant_purchase_error, Unset):
            merchant_purchase_error = UNSET
        elif isinstance(self.merchant_purchase_error, CommerceApiModelsResponsesMerchantPurchaseError):
            merchant_purchase_error = self.merchant_purchase_error.to_dict()
        else:
            merchant_purchase_error = self.merchant_purchase_error

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if failure_reason is not UNSET:
            field_dict["failureReason"] = failure_reason
        if merchant_purchase_error is not UNSET:
            field_dict["merchantPurchaseError"] = merchant_purchase_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_responses_merchant_purchase_error import (
            CommerceApiModelsResponsesMerchantPurchaseError,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))

        def _parse_failure_reason(data: object) -> CommerceApiModelsEnumsFailureReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                failure_reason_type_1 = CommerceApiModelsEnumsFailureReason(data)

                return failure_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceApiModelsEnumsFailureReason | None | Unset, data)

        failure_reason = _parse_failure_reason(d.pop("failureReason", UNSET))

        def _parse_merchant_purchase_error(
            data: object,
        ) -> CommerceApiModelsResponsesMerchantPurchaseError | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                merchant_purchase_error_type_1 = CommerceApiModelsResponsesMerchantPurchaseError.from_dict(data)

                return merchant_purchase_error_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceApiModelsResponsesMerchantPurchaseError | None | Unset, data)

        merchant_purchase_error = _parse_merchant_purchase_error(d.pop("merchantPurchaseError", UNSET))

        commerce_api_models_responses_error_response = cls(
            error_message=error_message,
            failure_reason=failure_reason,
            merchant_purchase_error=merchant_purchase_error,
        )

        return commerce_api_models_responses_error_response
