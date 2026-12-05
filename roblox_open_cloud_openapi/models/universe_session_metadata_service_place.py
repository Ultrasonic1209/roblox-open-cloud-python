from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UniverseSessionMetadataServicePlace")


@_attrs_define
class UniverseSessionMetadataServicePlace:
    """A place of a universe that play sessions were recorded in, together with the versions of it
    that were played.

        Attributes:
            place_id (str | Unset): Id of the place, as a string. The play session query accepts the same id as a number in
                `placeIds`.
            place_name (str | Unset): Name of the place. Empty when no name is available, and `InGameCreated` for a place
                created while the experience is running.
            versions (list[int] | Unset): Up to 100 of the most-played versions of the place, listed from newest to oldest.
    """

    place_id: str | Unset = UNSET
    place_name: str | Unset = UNSET
    versions: list[int] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        place_id = self.place_id

        place_name = self.place_name

        versions: list[int] | Unset = UNSET
        if not isinstance(self.versions, Unset):
            versions = self.versions

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if place_id is not UNSET:
            field_dict["placeId"] = place_id
        if place_name is not UNSET:
            field_dict["placeName"] = place_name
        if versions is not UNSET:
            field_dict["versions"] = versions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        place_id = d.pop("placeId", UNSET)

        place_name = d.pop("placeName", UNSET)

        versions = cast(list[int], d.pop("versions", UNSET))

        universe_session_metadata_service_place = cls(
            place_id=place_id,
            place_name=place_name,
            versions=versions,
        )

        return universe_session_metadata_service_place
