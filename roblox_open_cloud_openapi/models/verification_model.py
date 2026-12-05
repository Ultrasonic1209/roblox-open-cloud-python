from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.verification_status import VerificationStatus
from ..models.verification_type import VerificationType
from ..types import UNSET, Unset

T = TypeVar("T", bound="VerificationModel")


@_attrs_define
class VerificationModel:
    """
    Attributes:
        is_verified (bool | Unset): True if considered "marketplace verified"
        status (VerificationStatus | Unset):
        supported_types (list[VerificationType] | None | Unset): The list of supported verification types
    """

    is_verified: bool | Unset = UNSET
    status: VerificationStatus | Unset = UNSET
    supported_types: list[VerificationType] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_verified = self.is_verified

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        supported_types: list[str] | None | Unset
        if isinstance(self.supported_types, Unset):
            supported_types = UNSET
        elif isinstance(self.supported_types, list):
            supported_types = []
            for supported_types_type_0_item_data in self.supported_types:
                supported_types_type_0_item = supported_types_type_0_item_data.value
                supported_types.append(supported_types_type_0_item)

        else:
            supported_types = self.supported_types

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_verified is not UNSET:
            field_dict["isVerified"] = is_verified
        if status is not UNSET:
            field_dict["status"] = status
        if supported_types is not UNSET:
            field_dict["supportedTypes"] = supported_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_verified = d.pop("isVerified", UNSET)

        _status = d.pop("status", UNSET)
        status: VerificationStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = VerificationStatus(_status)

        def _parse_supported_types(data: object) -> list[VerificationType] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                supported_types_type_0 = []
                _supported_types_type_0 = data
                for supported_types_type_0_item_data in _supported_types_type_0:
                    supported_types_type_0_item = VerificationType(supported_types_type_0_item_data)

                    supported_types_type_0.append(supported_types_type_0_item)

                return supported_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[VerificationType] | None | Unset, data)

        supported_types = _parse_supported_types(d.pop("supportedTypes", UNSET))

        verification_model = cls(
            is_verified=is_verified,
            status=status,
            supported_types=supported_types,
        )

        return verification_model
