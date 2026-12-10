from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxCatalogApiCheckItemConfigurationAccessResponse")


@_attrs_define
class RobloxCatalogApiCheckItemConfigurationAccessResponse:
    """A model to represent CheckItemConfigurationAccess response.

    Attributes:
        is_allowed (bool | Unset): Whether the user is allowed to access the item configuration.
    """

    is_allowed: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_allowed = self.is_allowed

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_allowed is not UNSET:
            field_dict["isAllowed"] = is_allowed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_allowed = d.pop("isAllowed", UNSET)

        roblox_catalog_api_check_item_configuration_access_response = cls(
            is_allowed=is_allowed,
        )

        return roblox_catalog_api_check_item_configuration_access_response
