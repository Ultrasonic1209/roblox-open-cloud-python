from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExperienceReviewMetadata")


@_attrs_define
class ExperienceReviewMetadata:
    """Response model for experience review metadata

    Attributes:
        operating_system_type (str): Operating system type of reporting user. Example: iOS/Android/Windows/OSX/...
        device_type (str): Device type of reporting user. Example: Phone/Tablet/Computer/..
        is_new_user (bool | None | Unset): Whether the reviewer is new to the experience
        is_paying_user (bool | None | Unset): Whether the reviewer is a paying user
    """

    operating_system_type: str
    device_type: str
    is_new_user: bool | None | Unset = UNSET
    is_paying_user: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        operating_system_type = self.operating_system_type

        device_type = self.device_type

        is_new_user: bool | None | Unset
        if isinstance(self.is_new_user, Unset):
            is_new_user = UNSET
        else:
            is_new_user = self.is_new_user

        is_paying_user: bool | None | Unset
        if isinstance(self.is_paying_user, Unset):
            is_paying_user = UNSET
        else:
            is_paying_user = self.is_paying_user

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "operating_system_type": operating_system_type,
                "device_type": device_type,
            }
        )
        if is_new_user is not UNSET:
            field_dict["is_new_user"] = is_new_user
        if is_paying_user is not UNSET:
            field_dict["is_paying_user"] = is_paying_user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        operating_system_type = d.pop("operating_system_type")

        device_type = d.pop("device_type")

        def _parse_is_new_user(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_new_user = _parse_is_new_user(d.pop("is_new_user", UNSET))

        def _parse_is_paying_user(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_paying_user = _parse_is_paying_user(d.pop("is_paying_user", UNSET))

        experience_review_metadata = cls(
            operating_system_type=operating_system_type,
            device_type=device_type,
            is_new_user=is_new_user,
            is_paying_user=is_paying_user,
        )

        return experience_review_metadata
