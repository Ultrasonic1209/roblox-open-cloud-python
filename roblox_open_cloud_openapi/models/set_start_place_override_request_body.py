from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_location import DataStoreLocation


T = TypeVar("T", bound="SetStartPlaceOverrideRequestBody")


@_attrs_define
class SetStartPlaceOverrideRequestBody:
    """Request body for setting the start place override for a universe. The universe is
    identified by the route, so it is not part of the body.

        Attributes:
            data_store_location (DataStoreLocation | Unset): Describes where an attribute value exists in DataStore.
            new_player_place_id (int | None | Unset): The place players with no entry under the key start in. Must be a
                place in the universe.
                Null for none, which also clears a saved one.
    """

    data_store_location: DataStoreLocation | Unset = UNSET
    new_player_place_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data_store_location: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_store_location, Unset):
            data_store_location = self.data_store_location.to_dict()

        new_player_place_id: int | None | Unset
        if isinstance(self.new_player_place_id, Unset):
            new_player_place_id = UNSET
        else:
            new_player_place_id = self.new_player_place_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if data_store_location is not UNSET:
            field_dict["dataStoreLocation"] = data_store_location
        if new_player_place_id is not UNSET:
            field_dict["newPlayerPlaceId"] = new_player_place_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_location import DataStoreLocation  # noqa: PLC0415

        d = dict(src_dict)
        _data_store_location = d.pop("dataStoreLocation", UNSET)
        data_store_location: DataStoreLocation | Unset
        if isinstance(_data_store_location, Unset):
            data_store_location = UNSET
        else:
            data_store_location = DataStoreLocation.from_dict(_data_store_location)

        def _parse_new_player_place_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        new_player_place_id = _parse_new_player_place_id(d.pop("newPlayerPlaceId", UNSET))

        set_start_place_override_request_body = cls(
            data_store_location=data_store_location,
            new_player_place_id=new_player_place_id,
        )

        return set_start_place_override_request_body
