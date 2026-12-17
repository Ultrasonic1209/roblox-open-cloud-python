from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.restricted_entity import RestrictedEntity


T = TypeVar("T", bound="CanPublishRequest")


@_attrs_define
class CanPublishRequest:
    """
    Attributes:
        asset_ids (list[int] | None | Unset):
        restricted_entities (list[RestrictedEntity] | None | Unset):
        universe_id (int | None | Unset):
    """

    asset_ids: list[int] | None | Unset = UNSET
    restricted_entities: list[RestrictedEntity] | None | Unset = UNSET
    universe_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        asset_ids: list[int] | None | Unset
        if isinstance(self.asset_ids, Unset):
            asset_ids = UNSET
        elif isinstance(self.asset_ids, list):
            asset_ids = self.asset_ids

        else:
            asset_ids = self.asset_ids

        restricted_entities: list[dict[str, Any]] | None | Unset
        if isinstance(self.restricted_entities, Unset):
            restricted_entities = UNSET
        elif isinstance(self.restricted_entities, list):
            restricted_entities = []
            for restricted_entities_type_0_item_data in self.restricted_entities:
                restricted_entities_type_0_item = restricted_entities_type_0_item_data.to_dict()
                restricted_entities.append(restricted_entities_type_0_item)

        else:
            restricted_entities = self.restricted_entities

        universe_id: int | None | Unset
        if isinstance(self.universe_id, Unset):
            universe_id = UNSET
        else:
            universe_id = self.universe_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if asset_ids is not UNSET:
            field_dict["assetIds"] = asset_ids
        if restricted_entities is not UNSET:
            field_dict["restrictedEntities"] = restricted_entities
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.restricted_entity import RestrictedEntity  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_asset_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                asset_ids_type_0 = cast(list[int], data)

                return asset_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        asset_ids = _parse_asset_ids(d.pop("assetIds", UNSET))

        def _parse_restricted_entities(data: object) -> list[RestrictedEntity] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                restricted_entities_type_0 = []
                _restricted_entities_type_0 = data
                for restricted_entities_type_0_item_data in _restricted_entities_type_0:
                    restricted_entities_type_0_item = RestrictedEntity.from_dict(restricted_entities_type_0_item_data)

                    restricted_entities_type_0.append(restricted_entities_type_0_item)

                return restricted_entities_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RestrictedEntity] | None | Unset, data)

        restricted_entities = _parse_restricted_entities(d.pop("restrictedEntities", UNSET))

        def _parse_universe_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        universe_id = _parse_universe_id(d.pop("universeId", UNSET))

        can_publish_request = cls(
            asset_ids=asset_ids,
            restricted_entities=restricted_entities,
            universe_id=universe_id,
        )

        return can_publish_request
