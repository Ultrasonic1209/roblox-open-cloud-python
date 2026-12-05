from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.operation_status import OperationStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError
    from ..models.deep_copied_asset import DeepCopiedAsset


T = TypeVar("T", bound="GetDeepCopyOperationStatusResponse")


@_attrs_define
class GetDeepCopyOperationStatusResponse:
    """Response for a deep copy operation status query.

    Attributes:
        status (OperationStatus): Enum for operation status.
        result (DeepCopiedAsset | None | Unset): The result of the operation, if the operation succeeded.
        operation_error (CreatorAssetToolingApiOperationError | None | Unset): The operation error, if the operation
            failed.
    """

    status: OperationStatus
    result: DeepCopiedAsset | None | Unset = UNSET
    operation_error: CreatorAssetToolingApiOperationError | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError  # noqa: PLC0415
        from ..models.deep_copied_asset import DeepCopiedAsset  # noqa: PLC0415

        status = self.status.value

        result: dict[str, Any] | None | Unset
        if isinstance(self.result, Unset):
            result = UNSET
        elif isinstance(self.result, DeepCopiedAsset):
            result = self.result.to_dict()
        else:
            result = self.result

        operation_error: dict[str, Any] | None | Unset
        if isinstance(self.operation_error, Unset):
            operation_error = UNSET
        elif isinstance(self.operation_error, CreatorAssetToolingApiOperationError):
            operation_error = self.operation_error.to_dict()
        else:
            operation_error = self.operation_error

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
            }
        )
        if result is not UNSET:
            field_dict["result"] = result
        if operation_error is not UNSET:
            field_dict["operationError"] = operation_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_asset_tooling_api_operation_error import CreatorAssetToolingApiOperationError  # noqa: PLC0415
        from ..models.deep_copied_asset import DeepCopiedAsset  # noqa: PLC0415

        d = dict(src_dict)
        status = OperationStatus(d.pop("status"))

        def _parse_result(data: object) -> DeepCopiedAsset | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_1 = DeepCopiedAsset.from_dict(data)

                return result_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeepCopiedAsset | None | Unset, data)

        result = _parse_result(d.pop("result", UNSET))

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

        get_deep_copy_operation_status_response = cls(
            status=status,
            result=result,
            operation_error=operation_error,
        )

        return get_deep_copy_operation_status_response
