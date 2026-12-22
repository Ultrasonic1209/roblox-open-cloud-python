from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PresetValidationError")


@_attrs_define
class PresetValidationError:
    """PresetValidationError describes a validation failure for a category or preset in a draft.

    Attributes:
        category_index (int | Unset):
        preset_index (int | Unset):
        has_preset_index (bool | Unset): Gets whether the "preset_index" field is set
        error_code (None | str | Unset):
    """

    category_index: int | Unset = UNSET
    preset_index: int | Unset = UNSET
    has_preset_index: bool | Unset = UNSET
    error_code: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        category_index = self.category_index

        preset_index = self.preset_index

        has_preset_index = self.has_preset_index

        error_code: None | str | Unset
        if isinstance(self.error_code, Unset):
            error_code = UNSET
        else:
            error_code = self.error_code

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if category_index is not UNSET:
            field_dict["categoryIndex"] = category_index
        if preset_index is not UNSET:
            field_dict["presetIndex"] = preset_index
        if has_preset_index is not UNSET:
            field_dict["hasPresetIndex"] = has_preset_index
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category_index = d.pop("categoryIndex", UNSET)

        preset_index = d.pop("presetIndex", UNSET)

        has_preset_index = d.pop("hasPresetIndex", UNSET)

        def _parse_error_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_code = _parse_error_code(d.pop("errorCode", UNSET))

        preset_validation_error = cls(
            category_index=category_index,
            preset_index=preset_index,
            has_preset_index=has_preset_index,
            error_code=error_code,
        )

        return preset_validation_error
