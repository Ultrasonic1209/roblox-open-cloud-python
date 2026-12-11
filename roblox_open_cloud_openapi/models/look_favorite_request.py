from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.look_type import LookType
from ..types import UNSET, Unset

T = TypeVar("T", bound="LookFavoriteRequest")


@_attrs_define
class LookFavoriteRequest:
    """Request model for favoriting/unfavoriting a look

    Attributes:
        id (int | Unset): The look id
        look_type (LookType | Unset):
    """

    id: int | Unset = UNSET
    look_type: LookType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        look_type: str | Unset = UNSET
        if not isinstance(self.look_type, Unset):
            look_type = self.look_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if look_type is not UNSET:
            field_dict["lookType"] = look_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _look_type = d.pop("lookType", UNSET)
        look_type: LookType | Unset
        if isinstance(_look_type, Unset):
            look_type = UNSET
        else:
            look_type = LookType(_look_type)

        look_favorite_request = cls(
            id=id,
            look_type=look_type,
        )

        return look_favorite_request
