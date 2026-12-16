from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="PluginPermissionResponse")


@_attrs_define
class PluginPermissionResponse:
    """Base class for PluginPermissionResponse
    All data member names are camelCased instead of PascalCased because studio expects the JSON data returned to be
    camelCased.
    This is not an issue for converting requests from camelCase to PascalCase because C# handles the case conversion
    implicitly.

        Attributes:
            id (int): Gets or sets the PluginPermission Id.
            type_ (str): Gets or sets the PluginPermission Type.
            is_allowed (bool): Gets or sets the PluginPermission IsAllowed.
            updated (datetime.datetime): Gets or sets the PluginPermission update time.
            created (datetime.datetime): Gets or sets the PluginPermission creation time.
            domain (None | str | Unset): Gets or sets the HttpService Domain (will only be set for HttpService permissions).
    """

    id: int
    type_: str
    is_allowed: bool
    updated: datetime.datetime
    created: datetime.datetime
    domain: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        is_allowed = self.is_allowed

        updated = self.updated.isoformat()

        created = self.created.isoformat()

        domain: None | str | Unset
        if isinstance(self.domain, Unset):
            domain = UNSET
        else:
            domain = self.domain

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "isAllowed": is_allowed,
                "updated": updated,
                "created": created,
            }
        )
        if domain is not UNSET:
            field_dict["domain"] = domain

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = d.pop("type")

        is_allowed = d.pop("isAllowed")

        updated = datetime.datetime.fromisoformat(d.pop("updated"))

        created = datetime.datetime.fromisoformat(d.pop("created"))

        def _parse_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        domain = _parse_domain(d.pop("domain", UNSET))

        plugin_permission_response = cls(
            id=id,
            type_=type_,
            is_allowed=is_allowed,
            updated=updated,
            created=created,
            domain=domain,
        )

        return plugin_permission_response
