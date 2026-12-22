from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="GetUniverseAgeEstimationStatusResponse")


@_attrs_define
class GetUniverseAgeEstimationStatusResponse:
    """Whether the universe owner's AMP age estimation (FAE) check is verified,
    and whether that owner may invite playtesters.

        Attributes:
            is_age_estimation_verified (bool): True when the resolved owner is AMP age-estimation verified.
            can_invite_playtesters (bool): True when the resolved owner is AMP age-estimation verified and at least 9.
    """

    is_age_estimation_verified: bool
    can_invite_playtesters: bool

    def to_dict(self) -> dict[str, Any]:
        is_age_estimation_verified = self.is_age_estimation_verified

        can_invite_playtesters = self.can_invite_playtesters

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "isAgeEstimationVerified": is_age_estimation_verified,
                "canInvitePlaytesters": can_invite_playtesters,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_age_estimation_verified = d.pop("isAgeEstimationVerified")

        can_invite_playtesters = d.pop("canInvitePlaytesters")

        get_universe_age_estimation_status_response = cls(
            is_age_estimation_verified=is_age_estimation_verified,
            can_invite_playtesters=can_invite_playtesters,
        )

        return get_universe_age_estimation_status_response
