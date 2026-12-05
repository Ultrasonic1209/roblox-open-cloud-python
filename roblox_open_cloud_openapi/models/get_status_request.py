from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.operation_type import OperationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier


T = TypeVar("T", bound="GetStatusRequest")


@_attrs_define
class GetStatusRequest:
    """Request model for getting the status of an operation.

    Attributes:
        operation_type (OperationType | Unset): Enum for operation type.
        operation_id (None | str | Unset): The Operation ID, if available.
        source_asset_identifier (ExternalSourceAssetIdentifier | None | Unset): The
            CreatorAssetToolingApi.Models.Assets.ExternalSourceAssetIdentifier of the asset that the operation status is
            being requested for.

            Used as a fallback to identify the operation if the Operation ID is not available.
    """

    operation_type: OperationType | Unset = UNSET
    operation_id: None | str | Unset = UNSET
    source_asset_identifier: ExternalSourceAssetIdentifier | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier  # noqa: PLC0415

        operation_type: str | Unset = UNSET
        if not isinstance(self.operation_type, Unset):
            operation_type = self.operation_type.value

        operation_id: None | str | Unset
        if isinstance(self.operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = self.operation_id

        source_asset_identifier: dict[str, Any] | None | Unset
        if isinstance(self.source_asset_identifier, Unset):
            source_asset_identifier = UNSET
        elif isinstance(self.source_asset_identifier, ExternalSourceAssetIdentifier):
            source_asset_identifier = self.source_asset_identifier.to_dict()
        else:
            source_asset_identifier = self.source_asset_identifier

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if operation_type is not UNSET:
            field_dict["operationType"] = operation_type
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if source_asset_identifier is not UNSET:
            field_dict["sourceAssetIdentifier"] = source_asset_identifier

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier  # noqa: PLC0415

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

        def _parse_source_asset_identifier(data: object) -> ExternalSourceAssetIdentifier | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_asset_identifier_type_1 = ExternalSourceAssetIdentifier.from_dict(data)

                return source_asset_identifier_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExternalSourceAssetIdentifier | None | Unset, data)

        source_asset_identifier = _parse_source_asset_identifier(d.pop("sourceAssetIdentifier", UNSET))

        get_status_request = cls(
            operation_type=operation_type,
            operation_id=operation_id,
            source_asset_identifier=source_asset_identifier,
        )

        return get_status_request
