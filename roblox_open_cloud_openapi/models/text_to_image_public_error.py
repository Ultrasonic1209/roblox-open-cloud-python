from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.text_to_image_public_error_code import TextToImagePublicErrorCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="TextToImagePublicError")


@_attrs_define
class TextToImagePublicError:
    """Represents an error that occurred

    Attributes:
        error_code (TextToImagePublicErrorCode | Unset): The error types possible for ImageToMaterial errors
        message (None | str | Unset): Error message to report
    """

    error_code: TextToImagePublicErrorCode | Unset = UNSET
    message: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        error_code: str | Unset = UNSET
        if not isinstance(self.error_code, Unset):
            error_code = self.error_code.value

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _error_code = d.pop("errorCode", UNSET)
        error_code: TextToImagePublicErrorCode | Unset
        if isinstance(_error_code, Unset):
            error_code = UNSET
        else:
            error_code = TextToImagePublicErrorCode(_error_code)

        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))

        text_to_image_public_error = cls(
            error_code=error_code,
            message=message,
        )

        return text_to_image_public_error
