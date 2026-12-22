from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.preset_output import PresetOutput


T = TypeVar("T", bound="CategoryOutput")


@_attrs_define
class CategoryOutput:
    """CategoryOutput is a preset category with its presets in universe state.

    Attributes:
        id (None | str | Unset):
        name (None | str | Unset):
        state (None | str | Unset):
        presets (list[PresetOutput] | None | Unset):
        violation (None | str | Unset): Why this category failed. Absent when this scan found no failure for it. A
            partial rejection
            can set this while state stays APPROVED, for the language that was blocked. Uses the vocabulary
            on PresetOutput.violation.
        has_violation (bool | Unset): Gets whether the "violation" field is set
    """

    id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    state: None | str | Unset = UNSET
    presets: list[PresetOutput] | None | Unset = UNSET
    violation: None | str | Unset = UNSET
    has_violation: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        presets: list[dict[str, Any]] | None | Unset
        if isinstance(self.presets, Unset):
            presets = UNSET
        elif isinstance(self.presets, list):
            presets = []
            for presets_type_0_item_data in self.presets:
                presets_type_0_item = presets_type_0_item_data.to_dict()
                presets.append(presets_type_0_item)

        else:
            presets = self.presets

        violation: None | str | Unset
        if isinstance(self.violation, Unset):
            violation = UNSET
        else:
            violation = self.violation

        has_violation = self.has_violation

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if state is not UNSET:
            field_dict["state"] = state
        if presets is not UNSET:
            field_dict["presets"] = presets
        if violation is not UNSET:
            field_dict["violation"] = violation
        if has_violation is not UNSET:
            field_dict["hasViolation"] = has_violation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preset_output import PresetOutput  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_presets(data: object) -> list[PresetOutput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                presets_type_0 = []
                _presets_type_0 = data
                for presets_type_0_item_data in _presets_type_0:
                    presets_type_0_item = PresetOutput.from_dict(presets_type_0_item_data)

                    presets_type_0.append(presets_type_0_item)

                return presets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PresetOutput] | None | Unset, data)

        presets = _parse_presets(d.pop("presets", UNSET))

        def _parse_violation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        violation = _parse_violation(d.pop("violation", UNSET))

        has_violation = d.pop("hasViolation", UNSET)

        category_output = cls(
            id=id,
            name=name,
            state=state,
            presets=presets,
            violation=violation,
            has_violation=has_violation,
        )

        return category_output
