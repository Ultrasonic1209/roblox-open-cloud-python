from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.look_api_creator_type import LookApiCreatorType
from ..types import UNSET, Unset

T = TypeVar("T", bound="LookApiCreator")


@_attrs_define
class LookApiCreator:
    """Creator of an asset or bundle, curator of a look / avatar.

    Attributes:
        type_ (LookApiCreatorType | Unset): Type of creator, user or group.
        id (int | Unset):
        name (None | str | Unset):
        has_verified_badge (bool | Unset):
    """

    type_: LookApiCreatorType | Unset = UNSET
    id: int | Unset = UNSET
    name: None | str | Unset = UNSET
    has_verified_badge: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        has_verified_badge = self.has_verified_badge

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if has_verified_badge is not UNSET:
            field_dict["hasVerifiedBadge"] = has_verified_badge

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: LookApiCreatorType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = LookApiCreatorType(_type_)

        id = d.pop("id", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        has_verified_badge = d.pop("hasVerifiedBadge", UNSET)

        look_api_creator = cls(
            type_=type_,
            id=id,
            name=name,
            has_verified_badge=has_verified_badge,
        )

        return look_api_creator
