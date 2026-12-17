from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.create_game_server_request_server_type import CreateGameServerRequestServerType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateGameServerRequest")


@_attrs_define
class CreateGameServerRequest:
    """
    Attributes:
        server_type (CreateGameServerRequestServerType | Unset): Required. The type of GameServer to create:
            `TEAM_CREATE` or `TEAM_TEST`.
    """

    server_type: CreateGameServerRequestServerType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        server_type: str | Unset = UNSET
        if not isinstance(self.server_type, Unset):
            server_type = self.server_type.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if server_type is not UNSET:
            field_dict["serverType"] = server_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _server_type = d.pop("serverType", UNSET)
        server_type: CreateGameServerRequestServerType | Unset
        if isinstance(_server_type, Unset):
            server_type = UNSET
        else:
            server_type = CreateGameServerRequestServerType(_server_type)

        create_game_server_request = cls(
            server_type=server_type,
        )

        return create_game_server_request
