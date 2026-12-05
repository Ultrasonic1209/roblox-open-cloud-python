from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.creator_type import CreatorType

T = TypeVar("T", bound="CreatorAssetToolingApiCreator")


@_attrs_define
class CreatorAssetToolingApiCreator:
    """Representation of an asset creator.

    Attributes:
        creator_id (int): The ID of the creator.
        creator_type (CreatorType):
    """

    creator_id: int
    creator_type: CreatorType

    def to_dict(self) -> dict[str, Any]:
        creator_id = self.creator_id

        creator_type = self.creator_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "creatorId": creator_id,
                "creatorType": creator_type,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        creator_id = d.pop("creatorId")

        creator_type = CreatorType(d.pop("creatorType"))

        creator_asset_tooling_api_creator = cls(
            creator_id=creator_id,
            creator_type=creator_type,
        )

        return creator_asset_tooling_api_creator
