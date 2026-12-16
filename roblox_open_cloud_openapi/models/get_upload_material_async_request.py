from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetUploadMaterialAsyncRequest")


@_attrs_define
class GetUploadMaterialAsyncRequest:
    """Request of Roblox.MaterialVariants.MaterialGenerationService.Operations.GetUploadMaterialAsyncOperation

    Attributes:
        operation_id (UUID | Unset):
    """

    operation_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        operation_id: str | Unset = UNSET
        if not isinstance(self.operation_id, Unset):
            operation_id = str(self.operation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _operation_id = d.pop("operationId", UNSET)
        operation_id: UUID | Unset
        if isinstance(_operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = UUID(_operation_id)

        get_upload_material_async_request = cls(
            operation_id=operation_id,
        )

        return get_upload_material_async_request
