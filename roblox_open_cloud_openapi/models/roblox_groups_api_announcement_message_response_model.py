from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_groups_api_custom_forms_model import RobloxGroupsApiCustomFormsModel
    from ..models.roblox_groups_client_comment_content_model import RobloxGroupsClientCommentContentModel
    from ..models.roblox_groups_client_comment_reaction_model import RobloxGroupsClientCommentReactionModel
    from ..models.roblox_groups_client_media_attachment_model import RobloxGroupsClientMediaAttachmentModel


T = TypeVar("T", bound="RobloxGroupsApiAnnouncementMessageResponseModel")


@_attrs_define
class RobloxGroupsApiAnnouncementMessageResponseModel:
    """The body of an announcement: its text, image, and reactions.

    Attributes:
        id (str | Unset): The ID of the message.
        content (RobloxGroupsClientCommentContentModel | Unset):
        reactions (list[RobloxGroupsClientCommentReactionModel] | Unset): The reactions on the announcement.
        media (RobloxGroupsClientMediaAttachmentModel | Unset):
        form (RobloxGroupsApiCustomFormsModel | Unset): A poll: its questions, its results, and the caller's answer.
        content_to_display (RobloxGroupsClientCommentContentModel | Unset):
    """

    id: str | Unset = UNSET
    content: RobloxGroupsClientCommentContentModel | Unset = UNSET
    reactions: list[RobloxGroupsClientCommentReactionModel] | Unset = UNSET
    media: RobloxGroupsClientMediaAttachmentModel | Unset = UNSET
    form: RobloxGroupsApiCustomFormsModel | Unset = UNSET
    content_to_display: RobloxGroupsClientCommentContentModel | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content, Unset):
            content = self.content.to_dict()

        reactions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reactions, Unset):
            reactions = []
            for reactions_item_data in self.reactions:
                reactions_item = reactions_item_data.to_dict()
                reactions.append(reactions_item)

        media: dict[str, Any] | Unset = UNSET
        if not isinstance(self.media, Unset):
            media = self.media.to_dict()

        form: dict[str, Any] | Unset = UNSET
        if not isinstance(self.form, Unset):
            form = self.form.to_dict()

        content_to_display: dict[str, Any] | Unset = UNSET
        if not isinstance(self.content_to_display, Unset):
            content_to_display = self.content_to_display.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if content is not UNSET:
            field_dict["content"] = content
        if reactions is not UNSET:
            field_dict["reactions"] = reactions
        if media is not UNSET:
            field_dict["media"] = media
        if form is not UNSET:
            field_dict["form"] = form
        if content_to_display is not UNSET:
            field_dict["contentToDisplay"] = content_to_display

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_groups_api_custom_forms_model import RobloxGroupsApiCustomFormsModel  # noqa: PLC0415
        from ..models.roblox_groups_client_comment_content_model import RobloxGroupsClientCommentContentModel  # noqa: PLC0415
        from ..models.roblox_groups_client_comment_reaction_model import RobloxGroupsClientCommentReactionModel  # noqa: PLC0415
        from ..models.roblox_groups_client_media_attachment_model import RobloxGroupsClientMediaAttachmentModel  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        _content = d.pop("content", UNSET)
        content: RobloxGroupsClientCommentContentModel | Unset
        if isinstance(_content, Unset):
            content = UNSET
        else:
            content = RobloxGroupsClientCommentContentModel.from_dict(_content)

        _reactions = d.pop("reactions", UNSET)
        reactions: list[RobloxGroupsClientCommentReactionModel] | Unset = UNSET
        if _reactions is not UNSET:
            reactions = []
            for reactions_item_data in _reactions:
                reactions_item = RobloxGroupsClientCommentReactionModel.from_dict(reactions_item_data)

                reactions.append(reactions_item)

        _media = d.pop("media", UNSET)
        media: RobloxGroupsClientMediaAttachmentModel | Unset
        if isinstance(_media, Unset):
            media = UNSET
        else:
            media = RobloxGroupsClientMediaAttachmentModel.from_dict(_media)

        _form = d.pop("form", UNSET)
        form: RobloxGroupsApiCustomFormsModel | Unset
        if isinstance(_form, Unset):
            form = UNSET
        else:
            form = RobloxGroupsApiCustomFormsModel.from_dict(_form)

        _content_to_display = d.pop("contentToDisplay", UNSET)
        content_to_display: RobloxGroupsClientCommentContentModel | Unset
        if isinstance(_content_to_display, Unset):
            content_to_display = UNSET
        else:
            content_to_display = RobloxGroupsClientCommentContentModel.from_dict(_content_to_display)

        roblox_groups_api_announcement_message_response_model = cls(
            id=id,
            content=content,
            reactions=reactions,
            media=media,
            form=form,
            content_to_display=content_to_display,
        )

        return roblox_groups_api_announcement_message_response_model
