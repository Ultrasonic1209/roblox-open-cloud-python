from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.packages_api_creator_type import PackagesApiCreatorType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RestrictedEntity")


@_attrs_define
class RestrictedEntity:
    """
    Attributes:
        id (int | Unset):
        creator_type (PackagesApiCreatorType | Unset):
    """

    id: int | Unset = UNSET
    creator_type: PackagesApiCreatorType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        creator_type: int | Unset = UNSET
        if not isinstance(self.creator_type, Unset):
            creator_type = self.creator_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if creator_type is not UNSET:
            field_dict["creatorType"] = creator_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _creator_type = d.pop("creatorType", UNSET)
        creator_type: PackagesApiCreatorType | Unset
        if isinstance(_creator_type, Unset):
            creator_type = UNSET
        else:
            creator_type = PackagesApiCreatorType(_creator_type)

        restricted_entity = cls(
            id=id,
            creator_type=creator_type,
        )

        return restricted_entity
