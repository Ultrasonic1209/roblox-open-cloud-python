from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_client_feature_check import RobloxGroupsClientFeatureCheck
    from ..models.roblox_groups_client_post_comment_model import RobloxGroupsClientPostCommentModel


T = TypeVar("T", bound="RobloxGroupsClientGetPostCommentsResponse")


@_attrs_define
class RobloxGroupsClientGetPostCommentsResponse:
    """
    Attributes:
        comments (list[RobloxGroupsClientPostCommentModel] | Unset):
        previous_cursor (str | Unset):
        next_cursor (str | Unset):
        has_more (bool | Unset):
        feature_checks (list[RobloxGroupsClientFeatureCheck] | Unset):
    """

    comments: list[RobloxGroupsClientPostCommentModel] | Unset = UNSET
    previous_cursor: str | Unset = UNSET
    next_cursor: str | Unset = UNSET
    has_more: bool | Unset = UNSET
    feature_checks: list[RobloxGroupsClientFeatureCheck] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        comments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.comments, Unset):
            comments = []
            for comments_item_data in self.comments:
                comments_item = comments_item_data.to_dict()
                comments.append(comments_item)

        previous_cursor = self.previous_cursor

        next_cursor = self.next_cursor

        has_more = self.has_more

        feature_checks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.feature_checks, Unset):
            feature_checks = []
            for feature_checks_item_data in self.feature_checks:
                feature_checks_item = feature_checks_item_data.to_dict()
                feature_checks.append(feature_checks_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if comments is not UNSET:
            field_dict["comments"] = comments
        if previous_cursor is not UNSET:
            field_dict["previousCursor"] = previous_cursor
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if has_more is not UNSET:
            field_dict["hasMore"] = has_more
        if feature_checks is not UNSET:
            field_dict["featureChecks"] = feature_checks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_client_feature_check import RobloxGroupsClientFeatureCheck  # noqa: PLC0415
        from ..models.roblox_groups_client_post_comment_model import RobloxGroupsClientPostCommentModel  # noqa: PLC0415

        d = dict(src_dict)
        _comments = d.pop("comments", UNSET)
        comments: list[RobloxGroupsClientPostCommentModel] | Unset = UNSET
        if _comments is not UNSET:
            comments = []
            for comments_item_data in _comments:
                comments_item = RobloxGroupsClientPostCommentModel.from_dict(comments_item_data)

                comments.append(comments_item)

        previous_cursor = d.pop("previousCursor", UNSET)

        next_cursor = d.pop("nextCursor", UNSET)

        has_more = d.pop("hasMore", UNSET)

        _feature_checks = d.pop("featureChecks", UNSET)
        feature_checks: list[RobloxGroupsClientFeatureCheck] | Unset = UNSET
        if _feature_checks is not UNSET:
            feature_checks = []
            for feature_checks_item_data in _feature_checks:
                feature_checks_item = RobloxGroupsClientFeatureCheck.from_dict(feature_checks_item_data)

                feature_checks.append(feature_checks_item)

        roblox_groups_client_get_post_comments_response = cls(
            comments=comments,
            previous_cursor=previous_cursor,
            next_cursor=next_cursor,
            has_more=has_more,
            feature_checks=feature_checks,
        )

        return roblox_groups_client_get_post_comments_response
