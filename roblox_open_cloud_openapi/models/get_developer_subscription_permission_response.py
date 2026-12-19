from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetDeveloperSubscriptionPermissionResponse")


@_attrs_define
class GetDeveloperSubscriptionPermissionResponse:
    """GetDeveloperSubscriptionPermissionResponse.

    Attributes:
        can_user_edit_experience_subscription (bool | Unset): Boolean indicating whether the developer has permissions
            to the subscription.
    """

    can_user_edit_experience_subscription: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        can_user_edit_experience_subscription = self.can_user_edit_experience_subscription

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if can_user_edit_experience_subscription is not UNSET:
            field_dict["canUserEditExperienceSubscription"] = can_user_edit_experience_subscription

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        can_user_edit_experience_subscription = d.pop("canUserEditExperienceSubscription", UNSET)

        get_developer_subscription_permission_response = cls(
            can_user_edit_experience_subscription=can_user_edit_experience_subscription,
        )

        return get_developer_subscription_permission_response
