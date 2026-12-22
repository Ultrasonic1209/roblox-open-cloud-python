from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.creator_eligibility_enum import CreatorEligibilityEnum

if TYPE_CHECKING:
    from ..models.creator_publish_permission_tier_requirement import CreatorPublishPermissionTierRequirement


T = TypeVar("T", bound="CreatorPublishPermissionRequirement")


@_attrs_define
class CreatorPublishPermissionRequirement:
    """A creator publish-permission requirement and its current completion state.

    Attributes:
        id (CreatorEligibilityEnum): Requirements for a creator to be eligible.
        is_completed (bool): Whether the creator has completed this check.
        is_enabled (bool): Whether this check is live. `false` means the frontend should treat it as coming soon.
        tier_requirements (list[CreatorPublishPermissionTierRequirement]): Whether this requirement applies to each
            publish-permission column.
    """

    id: CreatorEligibilityEnum
    is_completed: bool
    is_enabled: bool
    tier_requirements: list[CreatorPublishPermissionTierRequirement]

    def to_dict(self) -> dict[str, Any]:
        id = self.id.value

        is_completed = self.is_completed

        is_enabled = self.is_enabled

        tier_requirements = []
        for tier_requirements_item_data in self.tier_requirements:
            tier_requirements_item = tier_requirements_item_data.to_dict()
            tier_requirements.append(tier_requirements_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "isCompleted": is_completed,
                "isEnabled": is_enabled,
                "tierRequirements": tier_requirements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_publish_permission_tier_requirement import CreatorPublishPermissionTierRequirement  # noqa: PLC0415

        d = dict(src_dict)
        id = CreatorEligibilityEnum(d.pop("id"))

        is_completed = d.pop("isCompleted")

        is_enabled = d.pop("isEnabled")

        tier_requirements = []
        _tier_requirements = d.pop("tierRequirements")
        for tier_requirements_item_data in _tier_requirements:
            tier_requirements_item = CreatorPublishPermissionTierRequirement.from_dict(tier_requirements_item_data)

            tier_requirements.append(tier_requirements_item)

        creator_publish_permission_requirement = cls(
            id=id,
            is_completed=is_completed,
            is_enabled=is_enabled,
            tier_requirements=tier_requirements,
        )

        return creator_publish_permission_requirement
