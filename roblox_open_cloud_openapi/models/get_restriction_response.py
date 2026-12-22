from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetRestrictionResponse")


@_attrs_define
class GetRestrictionResponse:
    """
    Attributes:
        is_restricted (bool | Unset):
        restriction_message (str | Unset):
    """

    is_restricted: bool | Unset = UNSET
    restriction_message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_restricted = self.is_restricted

        restriction_message = self.restriction_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if is_restricted is not UNSET:
            field_dict["is_restricted"] = is_restricted
        if restriction_message is not UNSET:
            field_dict["restriction_message"] = restriction_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_restricted = d.pop("is_restricted", UNSET)

        restriction_message = d.pop("restriction_message", UNSET)

        get_restriction_response = cls(
            is_restricted=is_restricted,
            restriction_message=restriction_message,
        )

        get_restriction_response.additional_properties = d
        return get_restriction_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
