from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe_session_metadata_service_place import UniverseSessionMetadataServicePlace


T = TypeVar("T", bound="GetSessionPlacesWithVersionsResponse")


@_attrs_define
class GetSessionPlacesWithVersionsResponse:
    """The places of a universe that had play sessions in the last 30 days. At most 1000 places,
    most played first.

        Attributes:
            places (list[UniverseSessionMetadataServicePlace] | Unset): The places, most played first.
    """

    places: list[UniverseSessionMetadataServicePlace] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        places: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.places, Unset):
            places = []
            for places_item_data in self.places:
                places_item = places_item_data.to_dict()
                places.append(places_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if places is not UNSET:
            field_dict["places"] = places

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.universe_session_metadata_service_place import UniverseSessionMetadataServicePlace  # noqa: PLC0415

        d = dict(src_dict)
        _places = d.pop("places", UNSET)
        places: list[UniverseSessionMetadataServicePlace] | Unset = UNSET
        if _places is not UNSET:
            places = []
            for places_item_data in _places:
                places_item = UniverseSessionMetadataServicePlace.from_dict(places_item_data)

                places.append(places_item)

        get_session_places_with_versions_response = cls(
            places=places,
        )

        return get_session_places_with_versions_response
