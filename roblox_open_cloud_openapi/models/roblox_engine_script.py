from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.run_context_type import RunContextType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxEngineScript")


@_attrs_define
class RobloxEngineScript:
    """A Script is a Lua code container that can access server-side objects, properties, and events, such as to award
    badges to players using BadgeService, while LocalScripts on the client cannot.

        Attributes:
            enabled (bool | Unset): Determines whether the BaseScript will run or not.
            run_context (RunContextType | Unset): Legacy

                Server

                Client

                Plugin
            source (str | Unset): The code to be executed.
    """

    enabled: bool | Unset = UNSET
    run_context: RunContextType | Unset = UNSET
    source: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        run_context: str | Unset = UNSET
        if not isinstance(self.run_context, Unset):
            run_context = self.run_context.value

        source = self.source

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if enabled is not UNSET:
            field_dict["Enabled"] = enabled
        if run_context is not UNSET:
            field_dict["RunContext"] = run_context
        if source is not UNSET:
            field_dict["Source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("Enabled", UNSET)

        _run_context = d.pop("RunContext", UNSET)
        run_context: RunContextType | Unset
        if isinstance(_run_context, Unset):
            run_context = UNSET
        else:
            run_context = RunContextType(_run_context)

        source = d.pop("Source", UNSET)

        roblox_engine_script = cls(
            enabled=enabled,
            run_context=run_context,
            source=source,
        )

        return roblox_engine_script
