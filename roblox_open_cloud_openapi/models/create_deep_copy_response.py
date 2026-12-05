from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.operation_type import OperationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError


T = TypeVar("T", bound="CreateDeepCopyResponse")


@_attrs_define
class CreateDeepCopyResponse:
    """Response for creating a deep copy operation.

    Attributes:
        operation_type (OperationType | Unset): Enum for operation type.
        operation_id (None | str | Unset): The unique identifier for the operation.
        operation_error (CreatorAssetToolingApiOperationError | None | Unset): The
            CreatorAssetToolingApi.Models.Responses.CreateDeepCopyResponse.OperationError, if the operation creation failed.
    """

    operation_type: OperationType | Unset = UNSET
    operation_id: None | str | Unset = UNSET
    operation_error: CreatorAssetToolingApiOperationError | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError  # noqa: PLC0415

        operation_type: str | Unset = UNSET
        if not isinstance(self.operation_type, Unset):
            operation_type = self.operation_type.value

        operation_id: None | str | Unset
        if isinstance(self.operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = self.operation_id

        operation_error: dict[str, Any] | None | Unset
        if isinstance(self.operation_error, Unset):
            operation_error = UNSET
        elif isinstance(self.operation_error, CreatorAssetToolingApiOperationError):
            operation_error = self.operation_error.to_dict()
        else:
            operation_error = self.operation_error

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if operation_type is not UNSET:
            field_dict["operationType"] = operation_type
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if operation_error is not UNSET:
            field_dict["operationError"] = operation_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError  # noqa: PLC0415

        d = dict(src_dict)
        _operation_type = d.pop("operationType", UNSET)
        operation_type: OperationType | Unset
        if isinstance(_operation_type, Unset):
            operation_type = UNSET
        else:
            operation_type = OperationType(_operation_type)

        def _parse_operation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        operation_id = _parse_operation_id(d.pop("operationId", UNSET))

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

        create_deep_copy_response = cls(
            operation_type=operation_type,
            operation_id=operation_id,
            operation_error=operation_error,
        )

        return create_deep_copy_response
