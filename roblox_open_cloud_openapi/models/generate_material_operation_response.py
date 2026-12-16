from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.text_to_image_public_error import TextToImagePublicError


T = TypeVar("T", bound="GenerateMaterialOperationResponse")


@_attrs_define
class GenerateMaterialOperationResponse:
    """The operation response for a !:GenerateMaterialAsyncOperation

    Attributes:
        operation_id (UUID | Unset): The operation id
        error (None | TextToImagePublicError | Unset): Public error code for fialure
        filtered_text (None | str | Unset): The text used to generate the color map. Can be used to give user feedback.
    """

    operation_id: UUID | Unset = UNSET
    error: None | TextToImagePublicError | Unset = UNSET
    filtered_text: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.text_to_image_public_error import TextToImagePublicError  # noqa: PLC0415

        operation_id: str | Unset = UNSET
        if not isinstance(self.operation_id, Unset):
            operation_id = str(self.operation_id)

        error: dict[str, Any] | None | Unset
        if isinstance(self.error, Unset):
            error = UNSET
        elif isinstance(self.error, TextToImagePublicError):
            error = self.error.to_dict()
        else:
            error = self.error

        filtered_text: None | str | Unset
        if isinstance(self.filtered_text, Unset):
            filtered_text = UNSET
        else:
            filtered_text = self.filtered_text

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if error is not UNSET:
            field_dict["error"] = error
        if filtered_text is not UNSET:
            field_dict["filteredText"] = filtered_text

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.text_to_image_public_error import TextToImagePublicError  # noqa: PLC0415

        d = dict(src_dict)
        _operation_id = d.pop("operationId", UNSET)
        operation_id: UUID | Unset
        if isinstance(_operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = UUID(_operation_id)

        def _parse_error(data: object) -> None | TextToImagePublicError | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                error_type_1 = TextToImagePublicError.from_dict(data)

                return error_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TextToImagePublicError | Unset, data)

        error = _parse_error(d.pop("error", UNSET))

        def _parse_filtered_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filtered_text = _parse_filtered_text(d.pop("filteredText", UNSET))

        generate_material_operation_response = cls(
            operation_id=operation_id,
            error=error,
            filtered_text=filtered_text,
        )

        return generate_material_operation_response
