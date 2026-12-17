from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.game_server_response import GameServerResponse


T = TypeVar("T", bound="DmaasListGameServersResponse")


@_attrs_define
class DmaasListGameServersResponse:
    """
    Attributes:
        game_servers (list[GameServerResponse] | None | Unset):
        next_page_token (None | str | Unset): Opaque token for the next page; null/absent when there are no more
            results. Pass it back as
            the `pageToken` query parameter to fetch the next page.
    """

    game_servers: list[GameServerResponse] | None | Unset = UNSET
    next_page_token: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        game_servers: list[dict[str, Any]] | None | Unset
        if isinstance(self.game_servers, Unset):
            game_servers = UNSET
        elif isinstance(self.game_servers, list):
            game_servers = []
            for game_servers_type_0_item_data in self.game_servers:
                game_servers_type_0_item = game_servers_type_0_item_data.to_dict()
                game_servers.append(game_servers_type_0_item)

        else:
            game_servers = self.game_servers

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if game_servers is not UNSET:
            field_dict["gameServers"] = game_servers
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.game_server_response import GameServerResponse  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_game_servers(data: object) -> list[GameServerResponse] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                game_servers_type_0 = []
                _game_servers_type_0 = data
                for game_servers_type_0_item_data in _game_servers_type_0:
                    game_servers_type_0_item = GameServerResponse.from_dict(game_servers_type_0_item_data)

                    game_servers_type_0.append(game_servers_type_0_item)

                return game_servers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GameServerResponse] | None | Unset, data)

        game_servers = _parse_game_servers(d.pop("gameServers", UNSET))

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        dmaas_list_game_servers_response = cls(
            game_servers=game_servers,
            next_page_token=next_page_token,
        )

        return dmaas_list_game_servers_response
