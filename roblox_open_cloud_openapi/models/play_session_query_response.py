from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.play_session import PlaySession


T = TypeVar("T", bound="PlaySessionQueryResponse")


@_attrs_define
class PlaySessionQueryResponse:
    """The play sessions matching a query, most recently started first, and how many sessions matched.
    At most 500 sessions are returned. UniverseSessionMetadataService.PlaySessions.PlaySessionQueryResponse.TotalCount
    stops at 10,000, so a total of
    10,000 means there are at least 10,000 matches. A full list of 500 is the sign that older
    sessions may exist inside a narrower time window.

        Attributes:
            play_sessions (list[PlaySession] | Unset): The matching play sessions, ordered by start time descending. At most
                500.
            total_count (int | Unset): How many sessions match the filters. Exact up to 10,000. A value of 10,000 means
                there are
                10,000 or more matches.
    """

    play_sessions: list[PlaySession] | Unset = UNSET
    total_count: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        play_sessions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.play_sessions, Unset):
            play_sessions = []
            for play_sessions_item_data in self.play_sessions:
                play_sessions_item = play_sessions_item_data.to_dict()
                play_sessions.append(play_sessions_item)

        total_count = self.total_count

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if play_sessions is not UNSET:
            field_dict["playSessions"] = play_sessions
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.play_session import PlaySession  # noqa: PLC0415

        d = dict(src_dict)
        _play_sessions = d.pop("playSessions", UNSET)
        play_sessions: list[PlaySession] | Unset = UNSET
        if _play_sessions is not UNSET:
            play_sessions = []
            for play_sessions_item_data in _play_sessions:
                play_sessions_item = PlaySession.from_dict(play_sessions_item_data)

                play_sessions.append(play_sessions_item)

        total_count = d.pop("totalCount", UNSET)

        play_session_query_response = cls(
            play_sessions=play_sessions,
            total_count=total_count,
        )

        return play_session_query_response
