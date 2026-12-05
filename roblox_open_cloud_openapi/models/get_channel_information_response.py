from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.channel_id import ChannelId
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.capabilities import Capabilities
    from ..models.category import Category
    from ..models.comment import Comment
    from ..models.metadata import Metadata


T = TypeVar("T", bound="GetChannelInformationResponse")


@_attrs_define
class GetChannelInformationResponse:
    """Represents the response model for retrieving channel information for a given user and asset.
    Includes details about the channel, asset, capabilities, categories, comment, and review form metadata.

        Attributes:
            channel_id (ChannelId): ID of the channel.
            asset_id (int):
            capabilities (Capabilities | None): Represents the user's capabilities within a channel.
                Details their permissions for submitting reviews, category options, and comments.
            categories (list[Category] | None | Unset):
            comment (Comment | None | Unset): Represents configuration for the comment input field in the review form.
                Includes detail likes the label, placeholder text, and character length restrictions.
            metadata (Metadata | None | Unset): Represents metadata for the review submission form, including disclaimers
                and button labels.
    """

    channel_id: ChannelId
    asset_id: int
    capabilities: Capabilities | None
    categories: list[Category] | None | Unset = UNSET
    comment: Comment | None | Unset = UNSET
    metadata: Metadata | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.capabilities import Capabilities  # noqa: PLC0415
        from ..models.comment import Comment  # noqa: PLC0415
        from ..models.metadata import Metadata  # noqa: PLC0415

        channel_id = self.channel_id.value

        asset_id = self.asset_id

        capabilities: dict[str, Any] | None
        if isinstance(self.capabilities, Capabilities):
            capabilities = self.capabilities.to_dict()
        else:
            capabilities = self.capabilities

        categories: list[dict[str, Any]] | None | Unset
        if isinstance(self.categories, Unset):
            categories = UNSET
        elif isinstance(self.categories, list):
            categories = []
            for categories_type_0_item_data in self.categories:
                categories_type_0_item = categories_type_0_item_data.to_dict()
                categories.append(categories_type_0_item)

        else:
            categories = self.categories

        comment: dict[str, Any] | None | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        elif isinstance(self.comment, Comment):
            comment = self.comment.to_dict()
        else:
            comment = self.comment

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, Metadata):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "channel_id": channel_id,
                "asset_id": asset_id,
                "capabilities": capabilities,
            }
        )
        if categories is not UNSET:
            field_dict["categories"] = categories
        if comment is not UNSET:
            field_dict["comment"] = comment
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.capabilities import Capabilities  # noqa: PLC0415
        from ..models.category import Category  # noqa: PLC0415
        from ..models.comment import Comment  # noqa: PLC0415
        from ..models.metadata import Metadata  # noqa: PLC0415

        d = dict(src_dict)
        channel_id = ChannelId(d.pop("channel_id"))

        asset_id = d.pop("asset_id")

        def _parse_capabilities(data: object) -> Capabilities | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                capabilities_type_1 = Capabilities.from_dict(data)

                return capabilities_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Capabilities | None, data)

        capabilities = _parse_capabilities(d.pop("capabilities"))

        def _parse_categories(data: object) -> list[Category] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                categories_type_0 = []
                _categories_type_0 = data
                for categories_type_0_item_data in _categories_type_0:
                    categories_type_0_item = Category.from_dict(categories_type_0_item_data)

                    categories_type_0.append(categories_type_0_item)

                return categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Category] | None | Unset, data)

        categories = _parse_categories(d.pop("categories", UNSET))

        def _parse_comment(data: object) -> Comment | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                comment_type_1 = Comment.from_dict(data)

                return comment_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Comment | None | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))

        def _parse_metadata(data: object) -> Metadata | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_1 = Metadata.from_dict(data)

                return metadata_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Metadata | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        get_channel_information_response = cls(
            channel_id=channel_id,
            asset_id=asset_id,
            capabilities=capabilities,
            categories=categories,
            comment=comment,
            metadata=metadata,
        )

        return get_channel_information_response
