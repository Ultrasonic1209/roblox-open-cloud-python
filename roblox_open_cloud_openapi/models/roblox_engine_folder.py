from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="RobloxEngineFolder")


@_attrs_define
class RobloxEngineFolder:
    """A simple container used to hold and organize Roblox instances."""

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        roblox_engine_folder = cls()

        return roblox_engine_folder
