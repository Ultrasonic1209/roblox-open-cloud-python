from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.text_to_image_public_error import TextToImagePublicError


T = TypeVar("T", bound="UploadMaterialAsyncResponse")


@_attrs_define
class UploadMaterialAsyncResponse:
    """Response of !:UploadMaterialOperation

    Attributes:
        operation_id (UUID | Unset): Roblox asset ids for the generated material
        error (None | TextToImagePublicError | Unset): Public error
    """

    operation_id: UUID | Unset = UNSET
    error: None | TextToImagePublicError | Unset = UNSET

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

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if error is not UNSET:
            field_dict["error"] = error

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

        upload_material_async_response = cls(
            operation_id=operation_id,
            error=error,
        )

        return upload_material_async_response
