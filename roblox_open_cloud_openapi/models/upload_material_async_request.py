from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UploadMaterialAsyncRequest")


@_attrs_define
class UploadMaterialAsyncRequest:
    """Request of Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation

    Attributes:
        operation_id (UUID | Unset):
        sample_ids (list[int] | None | Unset):
    """

    operation_id: UUID | Unset = UNSET
    sample_ids: list[int] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        operation_id: str | Unset = UNSET
        if not isinstance(self.operation_id, Unset):
            operation_id = str(self.operation_id)

        sample_ids: list[int] | None | Unset
        if isinstance(self.sample_ids, Unset):
            sample_ids = UNSET
        elif isinstance(self.sample_ids, list):
            sample_ids = self.sample_ids

        else:
            sample_ids = self.sample_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if sample_ids is not UNSET:
            field_dict["sampleIds"] = sample_ids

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

        def _parse_sample_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sample_ids_type_0 = cast(list[int], data)

                return sample_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        sample_ids = _parse_sample_ids(d.pop("sampleIds", UNSET))

        upload_material_async_request = cls(
            operation_id=operation_id,
            sample_ids=sample_ids,
        )

        return upload_material_async_request
