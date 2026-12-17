from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="Universe")


@_attrs_define
class Universe:
    """Contains the Universe details.

    Attributes:
        universe_id (int): Universe Id
        universe_name (str): Name of the universe
        root_place_id (int): Root place Id.
    """

    universe_id: int
    universe_name: str
    root_place_id: int

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        universe_name = self.universe_name

        root_place_id = self.root_place_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "universeId": universe_id,
                "universeName": universe_name,
                "rootPlaceId": root_place_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        universe_id = d.pop("universeId")

        universe_name = d.pop("universeName")

        root_place_id = d.pop("rootPlaceId")

        universe = cls(
            universe_id=universe_id,
            universe_name=universe_name,
            root_place_id=root_place_id,
        )

        return universe
