from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsClientCommentContentModel")


@_attrs_define
class RobloxGroupsClientCommentContentModel:
    """
    Attributes:
        plain_text (str | Unset):
        slate (str | Unset):
        markdown (str | Unset):
    """

    plain_text: str | Unset = UNSET
    slate: str | Unset = UNSET
    markdown: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        plain_text = self.plain_text

        slate = self.slate

        markdown = self.markdown

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if plain_text is not UNSET:
            field_dict["plainText"] = plain_text
        if slate is not UNSET:
            field_dict["slate"] = slate
        if markdown is not UNSET:
            field_dict["markdown"] = markdown

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plain_text = d.pop("plainText", UNSET)

        slate = d.pop("slate", UNSET)

        markdown = d.pop("markdown", UNSET)

        roblox_groups_client_comment_content_model = cls(
            plain_text=plain_text,
            slate=slate,
            markdown=markdown,
        )

        return roblox_groups_client_comment_content_model
