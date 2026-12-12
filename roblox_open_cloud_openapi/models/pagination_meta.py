from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PaginationMeta")


@_attrs_define
class PaginationMeta:
    """
    Attributes:
        current_page (int | Unset):
        last_page (int | Unset):
        per_page (int | Unset):
        total (int | Unset):
    """

    current_page: int | Unset = UNSET
    last_page: int | Unset = UNSET
    per_page: int | Unset = UNSET
    total: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        current_page = self.current_page

        last_page = self.last_page

        per_page = self.per_page

        total = self.total

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if current_page is not UNSET:
            field_dict["currentPage"] = current_page
        if last_page is not UNSET:
            field_dict["lastPage"] = last_page
        if per_page is not UNSET:
            field_dict["perPage"] = per_page
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        current_page = d.pop("currentPage", UNSET)

        last_page = d.pop("lastPage", UNSET)

        per_page = d.pop("perPage", UNSET)

        total = d.pop("total", UNSET)

        pagination_meta = cls(
            current_page=current_page,
            last_page=last_page,
            per_page=per_page,
            total=total,
        )

        return pagination_meta
