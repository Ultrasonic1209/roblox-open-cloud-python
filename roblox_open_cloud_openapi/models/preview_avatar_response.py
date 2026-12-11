from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.eligibility_check import EligibilityCheck
    from ..models.look_api_error_response import LookApiErrorResponse
    from ..models.preview_avatar import PreviewAvatar


T = TypeVar("T", bound="PreviewAvatarResponse")


@_attrs_define
class PreviewAvatarResponse:
    """Response model for preview avatar endpoint.

    Attributes:
        look (None | PreviewAvatar | Unset): The top level avatar that is supposed to be previewed.
        eligibility_checks (list[EligibilityCheck] | None | Unset): Eligibility checks evaluated for the previewed look
            (e.g. marketplace discoverability).
            Only returned for some Studio previews.
        error_code (int | None | Unset): Error code, if failed.
        error_description (None | str | Unset): Error description, if failed.
        warnings (list[LookApiErrorResponse] | None | Unset): Warning messages, if any.
    """

    look: None | PreviewAvatar | Unset = UNSET
    eligibility_checks: list[EligibilityCheck] | None | Unset = UNSET
    error_code: int | None | Unset = UNSET
    error_description: None | str | Unset = UNSET
    warnings: list[LookApiErrorResponse] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.preview_avatar import PreviewAvatar  # noqa: PLC0415

        look: dict[str, Any] | None | Unset
        if isinstance(self.look, Unset):
            look = UNSET
        elif isinstance(self.look, PreviewAvatar):
            look = self.look.to_dict()
        else:
            look = self.look

        eligibility_checks: list[dict[str, Any]] | None | Unset
        if isinstance(self.eligibility_checks, Unset):
            eligibility_checks = UNSET
        elif isinstance(self.eligibility_checks, list):
            eligibility_checks = []
            for eligibility_checks_type_0_item_data in self.eligibility_checks:
                eligibility_checks_type_0_item = eligibility_checks_type_0_item_data.to_dict()
                eligibility_checks.append(eligibility_checks_type_0_item)

        else:
            eligibility_checks = self.eligibility_checks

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
        if eligibility_checks is not UNSET:
            field_dict["eligibilityChecks"] = eligibility_checks
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if error_description is not UNSET:
            field_dict["errorDescription"] = error_description
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.eligibility_check import EligibilityCheck  # noqa: PLC0415
        from ..models.look_api_error_response import LookApiErrorResponse  # noqa: PLC0415
        from ..models.preview_avatar import PreviewAvatar  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_look(data: object) -> None | PreviewAvatar | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                look_type_1 = PreviewAvatar.from_dict(data)

                return look_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PreviewAvatar | Unset, data)

        look = _parse_look(d.pop("look", UNSET))

        def _parse_eligibility_checks(data: object) -> list[EligibilityCheck] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                eligibility_checks_type_0 = []
                _eligibility_checks_type_0 = data
                for eligibility_checks_type_0_item_data in _eligibility_checks_type_0:
                    eligibility_checks_type_0_item = EligibilityCheck.from_dict(eligibility_checks_type_0_item_data)

                    eligibility_checks_type_0.append(eligibility_checks_type_0_item)

                return eligibility_checks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EligibilityCheck] | None | Unset, data)

        eligibility_checks = _parse_eligibility_checks(d.pop("eligibilityChecks", UNSET))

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

        preview_avatar_response = cls(
            look=look,
            eligibility_checks=eligibility_checks,
            error_code=error_code,
            error_description=error_description,
            warnings=warnings,
        )

        return preview_avatar_response
