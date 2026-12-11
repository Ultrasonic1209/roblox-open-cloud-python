from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="UpsertCreatorAccountInfoResponse")


@_attrs_define
class UpsertCreatorAccountInfoResponse:
    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        upsert_creator_account_info_response = cls()

        return upsert_creator_account_info_response
