from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.developer_subscriptions_api_failure_reason import DeveloperSubscriptionsApiFailureReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateDeveloperSubscriptionProductResponse")


@_attrs_define
class UpdateDeveloperSubscriptionProductResponse:
    """UpdateDeveloperSubscriptionProductResponse

    Attributes:
        success (bool | Unset): Whether or not the update request succeeded
        failure_reason (DeveloperSubscriptionsApiFailureReason | None | Unset): If the update request did not succeed,
            reason for not succeeding
    """

    success: bool | Unset = UNSET
    failure_reason: DeveloperSubscriptionsApiFailureReason | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        failure_reason: None | str | Unset
        if isinstance(self.failure_reason, Unset):
            failure_reason = UNSET
        elif isinstance(self.failure_reason, DeveloperSubscriptionsApiFailureReason):
            failure_reason = self.failure_reason.value
        else:
            failure_reason = self.failure_reason

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if failure_reason is not UNSET:
            field_dict["failureReason"] = failure_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        success = d.pop("success", UNSET)

        def _parse_failure_reason(data: object) -> DeveloperSubscriptionsApiFailureReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                failure_reason_type_1 = DeveloperSubscriptionsApiFailureReason(data)

                return failure_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeveloperSubscriptionsApiFailureReason | None | Unset, data)

        failure_reason = _parse_failure_reason(d.pop("failureReason", UNSET))

        update_developer_subscription_product_response = cls(
            success=success,
            failure_reason=failure_reason,
        )

        return update_developer_subscription_product_response
