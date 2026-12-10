from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetVoteResponseType0")


@_attrs_define
class GetVoteResponseType0:
    """model for voting.

    Attributes:
        user_vote (bool | None | Unset): Gets or sets user vote.
    """

    user_vote: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user_vote: bool | None | Unset
        if isinstance(self.user_vote, Unset):
            user_vote = UNSET
        else:
            user_vote = self.user_vote

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if user_vote is not UNSET:
            field_dict["userVote"] = user_vote

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_user_vote(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        user_vote = _parse_user_vote(d.pop("userVote", UNSET))

        get_vote_response_type_0 = cls(
            user_vote=user_vote,
        )

        return get_vote_response_type_0
