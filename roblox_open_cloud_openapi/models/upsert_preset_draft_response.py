from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.preset_validation_error import PresetValidationError


T = TypeVar("T", bound="UpsertPresetDraftResponse")


@_attrs_define
class UpsertPresetDraftResponse:
    """UpsertPresetDraftResponse reports the resulting draft status on a successful save (HTTP 200),
    or validation errors on a failed save (HTTP 400). The draft is not persisted when validation fails.

        Attributes:
            preset_validation_errors (list[PresetValidationError] | None | Unset):
            status (None | str | Unset):
    """

    preset_validation_errors: list[PresetValidationError] | None | Unset = UNSET
    status: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        preset_validation_errors: list[dict[str, Any]] | None | Unset
        if isinstance(self.preset_validation_errors, Unset):
            preset_validation_errors = UNSET
        elif isinstance(self.preset_validation_errors, list):
            preset_validation_errors = []
            for preset_validation_errors_type_0_item_data in self.preset_validation_errors:
                preset_validation_errors_type_0_item = preset_validation_errors_type_0_item_data.to_dict()
                preset_validation_errors.append(preset_validation_errors_type_0_item)

        else:
            preset_validation_errors = self.preset_validation_errors

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if preset_validation_errors is not UNSET:
            field_dict["presetValidationErrors"] = preset_validation_errors
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preset_validation_error import PresetValidationError  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_preset_validation_errors(data: object) -> list[PresetValidationError] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                preset_validation_errors_type_0 = []
                _preset_validation_errors_type_0 = data
                for preset_validation_errors_type_0_item_data in _preset_validation_errors_type_0:
                    preset_validation_errors_type_0_item = PresetValidationError.from_dict(
                        preset_validation_errors_type_0_item_data
                    )

                    preset_validation_errors_type_0.append(preset_validation_errors_type_0_item)

                return preset_validation_errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PresetValidationError] | None | Unset, data)

        preset_validation_errors = _parse_preset_validation_errors(d.pop("presetValidationErrors", UNSET))

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        upsert_preset_draft_response = cls(
            preset_validation_errors=preset_validation_errors,
            status=status,
        )

        return upsert_preset_draft_response
