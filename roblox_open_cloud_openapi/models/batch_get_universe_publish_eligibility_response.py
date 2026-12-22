from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.batch_get_universe_publish_eligibility_response_universe_eligibilities import (
        BatchGetUniversePublishEligibilityResponseUniverseEligibilities,
    )


T = TypeVar("T", bound="BatchGetUniversePublishEligibilityResponse")


@_attrs_define
class BatchGetUniversePublishEligibilityResponse:
    """Response for batch getting universe publish eligibility.

    Attributes:
        universe_eligibilities (BatchGetUniversePublishEligibilityResponseUniverseEligibilities): Map of universe ID to
            its publishing eligibility. Keys are universe IDs.
    """

    universe_eligibilities: BatchGetUniversePublishEligibilityResponseUniverseEligibilities

    def to_dict(self) -> dict[str, Any]:
        universe_eligibilities = self.universe_eligibilities.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "universeEligibilities": universe_eligibilities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.batch_get_universe_publish_eligibility_response_universe_eligibilities import (
            BatchGetUniversePublishEligibilityResponseUniverseEligibilities,  # noqa: PLC0415
        )

        d = dict(src_dict)
        universe_eligibilities = BatchGetUniversePublishEligibilityResponseUniverseEligibilities.from_dict(
            d.pop("universeEligibilities")
        )

        batch_get_universe_publish_eligibility_response = cls(
            universe_eligibilities=universe_eligibilities,
        )

        return batch_get_universe_publish_eligibility_response
