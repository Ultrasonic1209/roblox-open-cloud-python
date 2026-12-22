from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="BatchGetUniversePublishEligibilityRequest")


@_attrs_define
class BatchGetUniversePublishEligibilityRequest:
    """Request to batch get universe publish eligibility for multiple users.

    Attributes:
        universe_ids (list[int]): The list of universe IDs to check eligibility for.
    """

    universe_ids: list[int]

    def to_dict(self) -> dict[str, Any]:
        universe_ids = self.universe_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "universeIds": universe_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        universe_ids = cast(list[int], d.pop("universeIds"))

        batch_get_universe_publish_eligibility_request = cls(
            universe_ids=universe_ids,
        )

        return batch_get_universe_publish_eligibility_request
