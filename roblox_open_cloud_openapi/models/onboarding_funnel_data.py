from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingFunnelData")


@_attrs_define
class OnboardingFunnelData:
    """The data definition for onboarding funnel signal [DEPRECATED].

    Attributes:
        dropoff_percentage (int | Unset):
        first_eligible_step (int | Unset):
        first_eligible_step_name (str | Unset):
    """

    dropoff_percentage: int | Unset = UNSET
    first_eligible_step: int | Unset = UNSET
    first_eligible_step_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        dropoff_percentage = self.dropoff_percentage

        first_eligible_step = self.first_eligible_step

        first_eligible_step_name = self.first_eligible_step_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if dropoff_percentage is not UNSET:
            field_dict["dropoffPercentage"] = dropoff_percentage
        if first_eligible_step is not UNSET:
            field_dict["firstEligibleStep"] = first_eligible_step
        if first_eligible_step_name is not UNSET:
            field_dict["firstEligibleStepName"] = first_eligible_step_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dropoff_percentage = d.pop("dropoffPercentage", UNSET)

        first_eligible_step = d.pop("firstEligibleStep", UNSET)

        first_eligible_step_name = d.pop("firstEligibleStepName", UNSET)

        onboarding_funnel_data = cls(
            dropoff_percentage=dropoff_percentage,
            first_eligible_step=first_eligible_step,
            first_eligible_step_name=first_eligible_step_name,
        )

        return onboarding_funnel_data
