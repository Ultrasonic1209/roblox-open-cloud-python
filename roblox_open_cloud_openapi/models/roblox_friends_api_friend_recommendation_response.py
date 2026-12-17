from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_friends_api_friend_recommendation import RobloxFriendsApiFriendRecommendation


T = TypeVar("T", bound="RobloxFriendsApiFriendRecommendationResponse")


@_attrs_define
class RobloxFriendsApiFriendRecommendationResponse:
    """A response model representing friend recommendations and associated metadata.

    Attributes:
        data (list[RobloxFriendsApiFriendRecommendation] | Unset): Data is an array of friend recommendations
        recommendation_request_id (str | Unset): Recommendation request id is used to link backend events with frontend
            events, trace
            back the server event and find details for every interaction with the recommendations.
    """

    data: list[RobloxFriendsApiFriendRecommendation] | Unset = UNSET
    recommendation_request_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        recommendation_request_id = self.recommendation_request_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if data is not UNSET:
            field_dict["data"] = data
        if recommendation_request_id is not UNSET:
            field_dict["recommendationRequestId"] = recommendation_request_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_friends_api_friend_recommendation import RobloxFriendsApiFriendRecommendation  # noqa: PLC0415

        d = dict(src_dict)
        _data = d.pop("data", UNSET)
        data: list[RobloxFriendsApiFriendRecommendation] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = RobloxFriendsApiFriendRecommendation.from_dict(data_item_data)

                data.append(data_item)

        recommendation_request_id = d.pop("recommendationRequestId", UNSET)

        roblox_friends_api_friend_recommendation_response = cls(
            data=data,
            recommendation_request_id=recommendation_request_id,
        )

        return roblox_friends_api_friend_recommendation_response
