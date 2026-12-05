from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.creator_asset_tooling_api_error_code import CreatorAssetToolingApiErrorCode
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreatorAssetToolingApiOperationError")


@_attrs_define
class CreatorAssetToolingApiOperationError:
    """The operation error object for results.

    Attributes:
        operation_error_code (CreatorAssetToolingApiErrorCode): Enum for customized error code in error responses.
        operation_error_message (None | str | Unset): The human-readable operation error message.
    """

    operation_error_code: CreatorAssetToolingApiErrorCode
    operation_error_message: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        operation_error_code = self.operation_error_code.value

        operation_error_message: None | str | Unset
        if isinstance(self.operation_error_message, Unset):
            operation_error_message = UNSET
        else:
            operation_error_message = self.operation_error_message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "operationErrorCode": operation_error_code,
            }
        )
        if operation_error_message is not UNSET:
            field_dict["operationErrorMessage"] = operation_error_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        operation_error_code = CreatorAssetToolingApiErrorCode(d.pop("operationErrorCode"))

        def _parse_operation_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        operation_error_message = _parse_operation_error_message(d.pop("operationErrorMessage", UNSET))

        creator_asset_tooling_api_operation_error = cls(
            operation_error_code=operation_error_code,
            operation_error_message=operation_error_message,
        )

        return creator_asset_tooling_api_operation_error
