from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.material_generation_service_operation_status import MaterialGenerationServiceOperationStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.generated_material import GeneratedMaterial
    from ..models.text_to_image_public_error import TextToImagePublicError


T = TypeVar("T", bound="GetGenerateMaterialOperationResponse")


@_attrs_define
class GetGenerateMaterialOperationResponse:
    """The operation response for a !:GetGenerateMaterialAsyncOperation

    Attributes:
        operation_id (UUID | Unset): The operation id
        status (MaterialGenerationServiceOperationStatus | Unset):
        materials (list[GeneratedMaterial] | None | Unset): Roblox asset ids for the generated material
        error (None | TextToImagePublicError | Unset): Public error code for fialure
    """

    operation_id: UUID | Unset = UNSET
    status: MaterialGenerationServiceOperationStatus | Unset = UNSET
    materials: list[GeneratedMaterial] | None | Unset = UNSET
    error: None | TextToImagePublicError | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.text_to_image_public_error import TextToImagePublicError  # noqa: PLC0415

        operation_id: str | Unset = UNSET
        if not isinstance(self.operation_id, Unset):
            operation_id = str(self.operation_id)

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        materials: list[dict[str, Any]] | None | Unset
        if isinstance(self.materials, Unset):
            materials = UNSET
        elif isinstance(self.materials, list):
            materials = []
            for materials_type_0_item_data in self.materials:
                materials_type_0_item = materials_type_0_item_data.to_dict()
                materials.append(materials_type_0_item)

        else:
            materials = self.materials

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
        if status is not UNSET:
            field_dict["status"] = status
        if materials is not UNSET:
            field_dict["materials"] = materials
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.generated_material import GeneratedMaterial  # noqa: PLC0415
        from ..models.text_to_image_public_error import TextToImagePublicError  # noqa: PLC0415

        d = dict(src_dict)
        _operation_id = d.pop("operationId", UNSET)
        operation_id: UUID | Unset
        if isinstance(_operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = UUID(_operation_id)

        _status = d.pop("status", UNSET)
        status: MaterialGenerationServiceOperationStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = MaterialGenerationServiceOperationStatus(_status)

        def _parse_materials(data: object) -> list[GeneratedMaterial] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                materials_type_0 = []
                _materials_type_0 = data
                for materials_type_0_item_data in _materials_type_0:
                    materials_type_0_item = GeneratedMaterial.from_dict(materials_type_0_item_data)

                    materials_type_0.append(materials_type_0_item)

                return materials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GeneratedMaterial] | None | Unset, data)

        materials = _parse_materials(d.pop("materials", UNSET))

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

        get_generate_material_operation_response = cls(
            operation_id=operation_id,
            status=status,
            materials=materials,
            error=error,
        )

        return get_generate_material_operation_response
