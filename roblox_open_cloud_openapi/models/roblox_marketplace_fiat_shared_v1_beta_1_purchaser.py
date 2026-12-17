from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_global_ids_v1_entity_id import RobloxGlobalIdsV1EntityId


T = TypeVar("T", bound="RobloxMarketplaceFiatSharedV1Beta1Purchaser")


@_attrs_define
class RobloxMarketplaceFiatSharedV1Beta1Purchaser:
    """
    Attributes:
        entity (RobloxGlobalIdsV1EntityId | Unset):
    """

    entity: RobloxGlobalIdsV1EntityId | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        entity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entity, Unset):
            entity = self.entity.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if entity is not UNSET:
            field_dict["entity"] = entity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_global_ids_v1_entity_id import RobloxGlobalIdsV1EntityId  # noqa: PLC0415

        d = dict(src_dict)
        _entity = d.pop("entity", UNSET)
        entity: RobloxGlobalIdsV1EntityId | Unset
        if isinstance(_entity, Unset):
            entity = UNSET
        else:
            entity = RobloxGlobalIdsV1EntityId.from_dict(_entity)

        roblox_marketplace_fiat_shared_v1_beta_1_purchaser = cls(
            entity=entity,
        )

        return roblox_marketplace_fiat_shared_v1_beta_1_purchaser
