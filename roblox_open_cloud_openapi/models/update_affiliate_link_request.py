from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.entity_type import EntityType
from ..models.fallback_type import FallbackType
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateAffiliateLinkRequest")


@_attrs_define
class UpdateAffiliateLinkRequest:
    """Request object in the put body to update Affiliate Link.
    Currently only allowing changes in campaign name and universe

        Attributes:
            link_id (str): The generated link Id.
            universe_id (int | None | Unset): Universe Id
                If this field is null, then the universe reference will be None.
            launch_data (None | str | Unset): Launch data
            new_owner_id (int | None | Unset): New link owner creator id
            new_owner_type (EntityType | None | Unset): New link owner creator type
            fallback_type (FallbackType | None | Unset): Fallback type
    """

    link_id: str
    universe_id: int | None | Unset = UNSET
    launch_data: None | str | Unset = UNSET
    new_owner_id: int | None | Unset = UNSET
    new_owner_type: EntityType | None | Unset = UNSET
    fallback_type: FallbackType | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        link_id = self.link_id

        universe_id: int | None | Unset
        if isinstance(self.universe_id, Unset):
            universe_id = UNSET
        else:
            universe_id = self.universe_id

        launch_data: None | str | Unset
        if isinstance(self.launch_data, Unset):
            launch_data = UNSET
        else:
            launch_data = self.launch_data

        new_owner_id: int | None | Unset
        if isinstance(self.new_owner_id, Unset):
            new_owner_id = UNSET
        else:
            new_owner_id = self.new_owner_id

        new_owner_type: None | str | Unset
        if isinstance(self.new_owner_type, Unset):
            new_owner_type = UNSET
        elif isinstance(self.new_owner_type, EntityType):
            new_owner_type = self.new_owner_type.value
        else:
            new_owner_type = self.new_owner_type

        fallback_type: None | str | Unset
        if isinstance(self.fallback_type, Unset):
            fallback_type = UNSET
        elif isinstance(self.fallback_type, FallbackType):
            fallback_type = self.fallback_type.value
        else:
            fallback_type = self.fallback_type

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "linkId": link_id,
            }
        )
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if launch_data is not UNSET:
            field_dict["launchData"] = launch_data
        if new_owner_id is not UNSET:
            field_dict["newOwnerId"] = new_owner_id
        if new_owner_type is not UNSET:
            field_dict["newOwnerType"] = new_owner_type
        if fallback_type is not UNSET:
            field_dict["fallbackType"] = fallback_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        link_id = d.pop("linkId")

        def _parse_universe_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        universe_id = _parse_universe_id(d.pop("universeId", UNSET))

        def _parse_launch_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        launch_data = _parse_launch_data(d.pop("launchData", UNSET))

        def _parse_new_owner_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        new_owner_id = _parse_new_owner_id(d.pop("newOwnerId", UNSET))

        def _parse_new_owner_type(data: object) -> EntityType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                new_owner_type_type_1 = EntityType(data)

                return new_owner_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EntityType | None | Unset, data)

        new_owner_type = _parse_new_owner_type(d.pop("newOwnerType", UNSET))

        def _parse_fallback_type(data: object) -> FallbackType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fallback_type_type_1 = FallbackType(data)

                return fallback_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FallbackType | None | Unset, data)

        fallback_type = _parse_fallback_type(d.pop("fallbackType", UNSET))

        update_affiliate_link_request = cls(
            link_id=link_id,
            universe_id=universe_id,
            launch_data=launch_data,
            new_owner_id=new_owner_id,
            new_owner_type=new_owner_type,
            fallback_type=fallback_type,
        )

        return update_affiliate_link_request
