from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="EligibilityCheck")


@_attrs_define
class EligibilityCheck:
    """Result of a single eligibility check evaluated against a previewed avatar look.

    Attributes:
        check_type (None | str | Unset): The type of eligibility check, such as marketplace discoverability.
        is_discoverable (bool | Unset): Whether the look satisfies this eligibility check.
    """

    check_type: None | str | Unset = UNSET
    is_discoverable: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        check_type: None | str | Unset
        if isinstance(self.check_type, Unset):
            check_type = UNSET
        else:
            check_type = self.check_type

        is_discoverable = self.is_discoverable

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if check_type is not UNSET:
            field_dict["checkType"] = check_type
        if is_discoverable is not UNSET:
            field_dict["isDiscoverable"] = is_discoverable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_check_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_type = _parse_check_type(d.pop("checkType", UNSET))

        is_discoverable = d.pop("isDiscoverable", UNSET)

        eligibility_check = cls(
            check_type=check_type,
            is_discoverable=is_discoverable,
        )

        return eligibility_check
