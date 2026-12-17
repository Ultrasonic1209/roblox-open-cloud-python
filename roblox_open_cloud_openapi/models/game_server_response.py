from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GameServerResponse")


@_attrs_define
class GameServerResponse:
    """
    Attributes:
        path (None | str):
        server_type (None | str):
        status (None | str):
        create_time (None | str | Unset):
        place_version (int | Unset):
    """

    path: None | str
    server_type: None | str
    status: None | str
    create_time: None | str | Unset = UNSET
    place_version: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path: None | str
        path = self.path

        server_type: None | str
        server_type = self.server_type

        status: None | str
        status = self.status

        create_time: None | str | Unset
        if isinstance(self.create_time, Unset):
            create_time = UNSET
        else:
            create_time = self.create_time

        place_version = self.place_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "serverType": server_type,
                "status": status,
            }
        )
        if create_time is not UNSET:
            field_dict["createTime"] = create_time
        if place_version is not UNSET:
            field_dict["placeVersion"] = place_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_path(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        path = _parse_path(d.pop("path"))

        def _parse_server_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        server_type = _parse_server_type(d.pop("serverType"))

        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))

        def _parse_create_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        create_time = _parse_create_time(d.pop("createTime", UNSET))

        place_version = d.pop("placeVersion", UNSET)

        game_server_response = cls(
            path=path,
            server_type=server_type,
            status=status,
            create_time=create_time,
            place_version=place_version,
        )

        return game_server_response
