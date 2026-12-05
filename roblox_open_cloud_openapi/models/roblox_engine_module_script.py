from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxEngineModuleScript")


@_attrs_define
class RobloxEngineModuleScript:
    """A ModuleScript is a type of Lua source container that runs once and must return exactly one value.

    Attributes:
        source (str | Unset): The code to be executed.
    """

    source: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if source is not UNSET:
            field_dict["Source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = d.pop("Source", UNSET)

        roblox_engine_module_script = cls(
            source=source,
        )

        return roblox_engine_module_script
