from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.look_api_error_response import LookApiErrorResponse
    from ..models.look_detail_v2 import LookDetailV2


T = TypeVar("T", bound="GetLookDetailResponseV2")


@_attrs_define
class GetLookDetailResponseV2:
    """Response for a single GET look detail

    Attributes:
        look (LookDetailV2 | None | Unset): Look complete with details required for purchase.
        error_code (int | None | Unset): Error code, if failed.
        error_description (None | str | Unset): Error description, if failed.
        warnings (list[LookApiErrorResponse] | None | Unset): Warning messages, if any.
    """

    look: LookDetailV2 | None | Unset = UNSET
    error_code: int | None | Unset = UNSET
    error_description: None | str | Unset = UNSET
    warnings: list[LookApiErrorResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.look_detail_v2 import LookDetailV2  # noqa: PLC0415

        look: dict[str, Any] | None | Unset
        if isinstance(self.look, Unset):
            look = UNSET
        elif isinstance(self.look, LookDetailV2):
            look = self.look.to_dict()
        else:
            look = self.look

        error_code: int | None | Unset
        if isinstance(self.error_code, Unset):
            error_code = UNSET
        else:
            error_code = self.error_code

        error_description: None | str | Unset
        if isinstance(self.error_description, Unset):
            error_description = UNSET
        else:
            error_description = self.error_description

        warnings: list[dict[str, Any]] | None | Unset
        if isinstance(self.warnings, Unset):
            warnings = UNSET
        elif isinstance(self.warnings, list):
            warnings = []
            for warnings_type_0_item_data in self.warnings:
                warnings_type_0_item = warnings_type_0_item_data.to_dict()
                warnings.append(warnings_type_0_item)

        else:
            warnings = self.warnings

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if look is not UNSET:
            field_dict["look"] = look
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if error_description is not UNSET:
            field_dict["errorDescription"] = error_description
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.look_api_error_response import LookApiErrorResponse  # noqa: PLC0415
        from ..models.look_detail_v2 import LookDetailV2  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_look(data: object) -> LookDetailV2 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                look_type_1 = LookDetailV2.from_dict(data)

                return look_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LookDetailV2 | None | Unset, data)

        look = _parse_look(d.pop("look", UNSET))

        def _parse_error_code(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        error_code = _parse_error_code(d.pop("errorCode", UNSET))

        def _parse_error_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_description = _parse_error_description(d.pop("errorDescription", UNSET))

        def _parse_warnings(data: object) -> list[LookApiErrorResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = []
                _warnings_type_0 = data
                for warnings_type_0_item_data in _warnings_type_0:
                    warnings_type_0_item = LookApiErrorResponse.from_dict(warnings_type_0_item_data)

                    warnings_type_0.append(warnings_type_0_item)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LookApiErrorResponse] | None | Unset, data)

        warnings = _parse_warnings(d.pop("warnings", UNSET))

        get_look_detail_response_v2 = cls(
            look=look,
            error_code=error_code,
            error_description=error_description,
            warnings=warnings,
        )

        return get_look_detail_response_v2
