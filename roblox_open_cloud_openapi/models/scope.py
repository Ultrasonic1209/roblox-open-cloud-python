from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.scope_type import ScopeType

T = TypeVar("T", bound="Scope")


@_attrs_define
class Scope:
    """Identifies the shop to operate on.

    Attributes:
        type_ (ScopeType): The type of scope that identifies a shop.
        scope_id (str): Identifier of the scoped resource (e.g. universe ID).
    """

    type_: ScopeType
    scope_id: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        scope_id = self.scope_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "scopeId": scope_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = ScopeType(d.pop("type"))

        scope_id = d.pop("scopeId")

        scope = cls(
            type_=type_,
            scope_id=scope_id,
        )

        return scope
