from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.v2_beta_1_moderation_status import V2Beta1ModerationStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_experience_descriptor_usages import V2Beta1ExperienceDescriptorUsages
    from ..models.v2_beta_1_moderator_descriptor_reasoning import V2Beta1ModeratorDescriptorReasoning


T = TypeVar("T", bound="V2Beta1Moderation")


@_attrs_define
class V2Beta1Moderation:
    """Moderation information with evaluated usages.

    Attributes:
        moderation_status (V2Beta1ModerationStatus | Unset): Status of Age Recommendation descriptor usages moderation.
            See v1/experience_guidelines_service.proto for more explanation.
        creator_usages (V2Beta1ExperienceDescriptorUsages | Unset): A collection of ExperienceDescriptorUsages.
        moderator_usages (V2Beta1ExperienceDescriptorUsages | Unset): A collection of ExperienceDescriptorUsages.
        moderator_reasoning (list[V2Beta1ModeratorDescriptorReasoning] | Unset):
    """

    moderation_status: V2Beta1ModerationStatus | Unset = UNSET
    creator_usages: V2Beta1ExperienceDescriptorUsages | Unset = UNSET
    moderator_usages: V2Beta1ExperienceDescriptorUsages | Unset = UNSET
    moderator_reasoning: list[V2Beta1ModeratorDescriptorReasoning] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        moderation_status: str | Unset = UNSET
        if not isinstance(self.moderation_status, Unset):
            moderation_status = self.moderation_status.value

        creator_usages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.creator_usages, Unset):
            creator_usages = self.creator_usages.to_dict()

        moderator_usages: dict[str, Any] | Unset = UNSET
        if not isinstance(self.moderator_usages, Unset):
            moderator_usages = self.moderator_usages.to_dict()

        moderator_reasoning: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.moderator_reasoning, Unset):
            moderator_reasoning = []
            for moderator_reasoning_item_data in self.moderator_reasoning:
                moderator_reasoning_item = moderator_reasoning_item_data.to_dict()
                moderator_reasoning.append(moderator_reasoning_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if moderation_status is not UNSET:
            field_dict["moderationStatus"] = moderation_status
        if creator_usages is not UNSET:
            field_dict["creatorUsages"] = creator_usages
        if moderator_usages is not UNSET:
            field_dict["moderatorUsages"] = moderator_usages
        if moderator_reasoning is not UNSET:
            field_dict["moderatorReasoning"] = moderator_reasoning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_experience_descriptor_usages import V2Beta1ExperienceDescriptorUsages  # noqa: PLC0415
        from ..models.v2_beta_1_moderator_descriptor_reasoning import V2Beta1ModeratorDescriptorReasoning  # noqa: PLC0415

        d = dict(src_dict)
        _moderation_status = d.pop("moderationStatus", UNSET)
        moderation_status: V2Beta1ModerationStatus | Unset
        if isinstance(_moderation_status, Unset):
            moderation_status = UNSET
        else:
            moderation_status = V2Beta1ModerationStatus(_moderation_status)

        _creator_usages = d.pop("creatorUsages", UNSET)
        creator_usages: V2Beta1ExperienceDescriptorUsages | Unset
        if isinstance(_creator_usages, Unset):
            creator_usages = UNSET
        else:
            creator_usages = V2Beta1ExperienceDescriptorUsages.from_dict(_creator_usages)

        _moderator_usages = d.pop("moderatorUsages", UNSET)
        moderator_usages: V2Beta1ExperienceDescriptorUsages | Unset
        if isinstance(_moderator_usages, Unset):
            moderator_usages = UNSET
        else:
            moderator_usages = V2Beta1ExperienceDescriptorUsages.from_dict(_moderator_usages)

        _moderator_reasoning = d.pop("moderatorReasoning", UNSET)
        moderator_reasoning: list[V2Beta1ModeratorDescriptorReasoning] | Unset = UNSET
        if _moderator_reasoning is not UNSET:
            moderator_reasoning = []
            for moderator_reasoning_item_data in _moderator_reasoning:
                moderator_reasoning_item = V2Beta1ModeratorDescriptorReasoning.from_dict(moderator_reasoning_item_data)

                moderator_reasoning.append(moderator_reasoning_item)

        v2_beta_1_moderation = cls(
            moderation_status=moderation_status,
            creator_usages=creator_usages,
            moderator_usages=moderator_usages,
            moderator_reasoning=moderator_reasoning,
        )

        return v2_beta_1_moderation
