from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.developer_subscriptions_api_error_response_details_type_0 import (
        DeveloperSubscriptionsApiErrorResponseDetailsType0,
    )


T = TypeVar("T", bound="DeveloperSubscriptionsApiErrorResponse")


@_attrs_define
class DeveloperSubscriptionsApiErrorResponse:
    """This is the base class for all custom Exceptions that are thrown in this API.

    Attributes:
        error_message (None | str | Unset): The human readable error message.
        failure_reason (int | Unset): The FailureReason for the exception. This should be used by the frontend for
            translations.
        hint (None | str | Unset): Hint for rendering in frontend
        details (DeveloperSubscriptionsApiErrorResponseDetailsType0 | None | Unset):
    """

    error_message: None | str | Unset = UNSET
    failure_reason: int | Unset = UNSET
    hint: None | str | Unset = UNSET
    details: DeveloperSubscriptionsApiErrorResponseDetailsType0 | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.developer_subscriptions_api_error_response_details_type_0 import (
            DeveloperSubscriptionsApiErrorResponseDetailsType0,  # noqa: PLC0415
        )

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        failure_reason = self.failure_reason

        hint: None | str | Unset
        if isinstance(self.hint, Unset):
            hint = UNSET
        else:
            hint = self.hint

        details: dict[str, Any] | None | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        elif isinstance(self.details, DeveloperSubscriptionsApiErrorResponseDetailsType0):
            details = self.details.to_dict()
        else:
            details = self.details

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if failure_reason is not UNSET:
            field_dict["failureReason"] = failure_reason
        if hint is not UNSET:
            field_dict["hint"] = hint
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_subscriptions_api_error_response_details_type_0 import (
            DeveloperSubscriptionsApiErrorResponseDetailsType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))

        failure_reason = d.pop("failureReason", UNSET)

        def _parse_hint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hint = _parse_hint(d.pop("hint", UNSET))

        def _parse_details(data: object) -> DeveloperSubscriptionsApiErrorResponseDetailsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                details_type_0 = DeveloperSubscriptionsApiErrorResponseDetailsType0.from_dict(data)

                return details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeveloperSubscriptionsApiErrorResponseDetailsType0 | None | Unset, data)

        details = _parse_details(d.pop("details", UNSET))

        developer_subscriptions_api_error_response = cls(
            error_message=error_message,
            failure_reason=failure_reason,
            hint=hint,
            details=details,
        )

        return developer_subscriptions_api_error_response
