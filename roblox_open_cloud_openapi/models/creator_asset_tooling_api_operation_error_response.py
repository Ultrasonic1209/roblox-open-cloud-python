from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError


T = TypeVar("T", bound="CreatorAssetToolingApiOperationErrorResponse")


@_attrs_define
class CreatorAssetToolingApiOperationErrorResponse:
    """The operation error object for responses.

    Attributes:
        operation_error (CreatorAssetToolingApiOperationError | None | Unset): The operation error object.
    """

    operation_error: CreatorAssetToolingApiOperationError | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError  # noqa: PLC0415

        operation_error: dict[str, Any] | None | Unset
        if isinstance(self.operation_error, Unset):
            operation_error = UNSET
        elif isinstance(self.operation_error, CreatorAssetToolingApiOperationError):
            operation_error = self.operation_error.to_dict()
        else:
            operation_error = self.operation_error

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if operation_error is not UNSET:
            field_dict["operationError"] = operation_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_operation_error(data: object) -> CreatorAssetToolingApiOperationError | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                operation_error_type_1 = CreatorAssetToolingApiOperationError.from_dict(data)

                return operation_error_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreatorAssetToolingApiOperationError | None | Unset, data)

        operation_error = _parse_operation_error(d.pop("operationError", UNSET))

        creator_asset_tooling_api_operation_error_response = cls(
            operation_error=operation_error,
        )

        return creator_asset_tooling_api_operation_error_response
