from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_friends_api_friend_recommendation_context_type import (
    RobloxFriendsApiFriendRecommendationContextType,
)
from ..models.roblox_friends_api_friend_recommendation_recommendation_type import (
    RobloxFriendsApiFriendRecommendationRecommendationType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_friends_api_friend_request import RobloxFriendsApiFriendRequest
    from ..models.roblox_friends_api_thumbnail_entities import RobloxFriendsApiThumbnailEntities


T = TypeVar("T", bound="RobloxFriendsApiFriendRecommendation")


@_attrs_define
class RobloxFriendsApiFriendRecommendation:
    """A response model representing a friend recommendation.

    Attributes:
        friend_request (RobloxFriendsApiFriendRequest | Unset): A response model representing a friend request.
        context_type (RobloxFriendsApiFriendRecommendationContextType | Unset): The friend recommendation context type.
            ['None' = 0, 'MutualFriends' = 1, 'Frequents' = 2, 'Contacts' = 3, 'Classmates' = 4]
        mutual_friends_list (list[str] | Unset): Mutual friends list.
        rank (int | Unset): Rank is used to order the sorting recommendations. Lower is higher priority.
        has_verified_badge (bool | Unset): The verified badge status of the user.
        contact_id (str | Unset): Contact id of the user, populated for Contact friend recommendations only.
        avatar_asset_hash_id (int | Unset): Avatar asset hash id, populated for Contact friend recommendations only.
        recommendation_type (RobloxFriendsApiFriendRecommendationRecommendationType | Unset): The friend recommendation
            type. ['None' = 0, 'Roblox' = 1, 'Platform' = 2]
        thumbnail_entities (RobloxFriendsApiThumbnailEntities | Unset): A response model representing a thumbnail
            entity.
        description (str | Unset):
        created (datetime.datetime | Unset):
        is_banned (bool | Unset):
        external_app_display_name (str | Unset):
        id (int | Unset):
        name (str | Unset):
        display_name (str | Unset):
    """

    friend_request: RobloxFriendsApiFriendRequest | Unset = UNSET
    context_type: RobloxFriendsApiFriendRecommendationContextType | Unset = UNSET
    mutual_friends_list: list[str] | Unset = UNSET
    rank: int | Unset = UNSET
    has_verified_badge: bool | Unset = UNSET
    contact_id: str | Unset = UNSET
    avatar_asset_hash_id: int | Unset = UNSET
    recommendation_type: RobloxFriendsApiFriendRecommendationRecommendationType | Unset = UNSET
    thumbnail_entities: RobloxFriendsApiThumbnailEntities | Unset = UNSET
    description: str | Unset = UNSET
    created: datetime.datetime | Unset = UNSET
    is_banned: bool | Unset = UNSET
    external_app_display_name: str | Unset = UNSET
    id: int | Unset = UNSET
    name: str | Unset = UNSET
    display_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        friend_request: dict[str, Any] | Unset = UNSET
        if not isinstance(self.friend_request, Unset):
            friend_request = self.friend_request.to_dict()

        context_type: int | Unset = UNSET
        if not isinstance(self.context_type, Unset):
            context_type = self.context_type.value

        mutual_friends_list: list[str] | Unset = UNSET
        if not isinstance(self.mutual_friends_list, Unset):
            mutual_friends_list = self.mutual_friends_list

        rank = self.rank

        has_verified_badge = self.has_verified_badge

        contact_id = self.contact_id

        avatar_asset_hash_id = self.avatar_asset_hash_id

        recommendation_type: int | Unset = UNSET
        if not isinstance(self.recommendation_type, Unset):
            recommendation_type = self.recommendation_type.value

        thumbnail_entities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.thumbnail_entities, Unset):
            thumbnail_entities = self.thumbnail_entities.to_dict()

        description = self.description

        created: str | Unset = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        is_banned = self.is_banned

        external_app_display_name = self.external_app_display_name

        id = self.id

        name = self.name

        display_name = self.display_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if friend_request is not UNSET:
            field_dict["friendRequest"] = friend_request
        if context_type is not UNSET:
            field_dict["contextType"] = context_type
        if mutual_friends_list is not UNSET:
            field_dict["mutualFriendsList"] = mutual_friends_list
        if rank is not UNSET:
            field_dict["rank"] = rank
        if has_verified_badge is not UNSET:
            field_dict["hasVerifiedBadge"] = has_verified_badge
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if avatar_asset_hash_id is not UNSET:
            field_dict["avatarAssetHashId"] = avatar_asset_hash_id
        if recommendation_type is not UNSET:
            field_dict["recommendationType"] = recommendation_type
        if thumbnail_entities is not UNSET:
            field_dict["thumbnailEntities"] = thumbnail_entities
        if description is not UNSET:
            field_dict["description"] = description
        if created is not UNSET:
            field_dict["created"] = created
        if is_banned is not UNSET:
            field_dict["isBanned"] = is_banned
        if external_app_display_name is not UNSET:
            field_dict["externalAppDisplayName"] = external_app_display_name
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if display_name is not UNSET:
            field_dict["displayName"] = display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_friends_api_friend_request import RobloxFriendsApiFriendRequest  # noqa: PLC0415
        from ..models.roblox_friends_api_thumbnail_entities import RobloxFriendsApiThumbnailEntities  # noqa: PLC0415

        d = dict(src_dict)
        _friend_request = d.pop("friendRequest", UNSET)
        friend_request: RobloxFriendsApiFriendRequest | Unset
        if isinstance(_friend_request, Unset):
            friend_request = UNSET
        else:
            friend_request = RobloxFriendsApiFriendRequest.from_dict(_friend_request)

        _context_type = d.pop("contextType", UNSET)
        context_type: RobloxFriendsApiFriendRecommendationContextType | Unset
        if isinstance(_context_type, Unset):
            context_type = UNSET
        else:
            context_type = RobloxFriendsApiFriendRecommendationContextType(_context_type)

        mutual_friends_list = cast(list[str], d.pop("mutualFriendsList", UNSET))

        rank = d.pop("rank", UNSET)

        has_verified_badge = d.pop("hasVerifiedBadge", UNSET)

        contact_id = d.pop("contactId", UNSET)

        avatar_asset_hash_id = d.pop("avatarAssetHashId", UNSET)

        _recommendation_type = d.pop("recommendationType", UNSET)
        recommendation_type: RobloxFriendsApiFriendRecommendationRecommendationType | Unset
        if isinstance(_recommendation_type, Unset):
            recommendation_type = UNSET
        else:
            recommendation_type = RobloxFriendsApiFriendRecommendationRecommendationType(_recommendation_type)

        _thumbnail_entities = d.pop("thumbnailEntities", UNSET)
        thumbnail_entities: RobloxFriendsApiThumbnailEntities | Unset
        if isinstance(_thumbnail_entities, Unset):
            thumbnail_entities = UNSET
        else:
            thumbnail_entities = RobloxFriendsApiThumbnailEntities.from_dict(_thumbnail_entities)

        description = d.pop("description", UNSET)

        _created = d.pop("created", UNSET)
        created: datetime.datetime | Unset
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = datetime.datetime.fromisoformat(_created)

        is_banned = d.pop("isBanned", UNSET)

        external_app_display_name = d.pop("externalAppDisplayName", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        display_name = d.pop("displayName", UNSET)

        roblox_friends_api_friend_recommendation = cls(
            friend_request=friend_request,
            context_type=context_type,
            mutual_friends_list=mutual_friends_list,
            rank=rank,
            has_verified_badge=has_verified_badge,
            contact_id=contact_id,
            avatar_asset_hash_id=avatar_asset_hash_id,
            recommendation_type=recommendation_type,
            thumbnail_entities=thumbnail_entities,
            description=description,
            created=created,
            is_banned=is_banned,
            external_app_display_name=external_app_display_name,
            id=id,
            name=name,
            display_name=display_name,
        )

        return roblox_friends_api_friend_recommendation
