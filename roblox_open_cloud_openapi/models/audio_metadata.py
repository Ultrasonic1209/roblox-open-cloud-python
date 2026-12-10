from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.audio_type import AudioType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AudioMetadata")


@_attrs_define
class AudioMetadata:
    """
    Attributes:
        title (str | Unset):
        artist (str | Unset):
        audio_type (AudioType | Unset):
        duration (int | Unset):
        tags (list[str] | Unset):
        music_album (str | Unset):
        audio_isrc (str | Unset):
        audio_category (str | Unset):
        audio_subcategory (str | Unset):
        audio_image_asset_id (int | Unset):
    """

    title: str | Unset = UNSET
    artist: str | Unset = UNSET
    audio_type: AudioType | Unset = UNSET
    duration: int | Unset = UNSET
    tags: list[str] | Unset = UNSET
    music_album: str | Unset = UNSET
    audio_isrc: str | Unset = UNSET
    audio_category: str | Unset = UNSET
    audio_subcategory: str | Unset = UNSET
    audio_image_asset_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        artist = self.artist

        audio_type: str | Unset = UNSET
        if not isinstance(self.audio_type, Unset):
            audio_type = self.audio_type.value

        duration = self.duration

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        music_album = self.music_album

        audio_isrc = self.audio_isrc

        audio_category = self.audio_category

        audio_subcategory = self.audio_subcategory

        audio_image_asset_id = self.audio_image_asset_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if title is not UNSET:
            field_dict["title"] = title
        if artist is not UNSET:
            field_dict["artist"] = artist
        if audio_type is not UNSET:
            field_dict["audioType"] = audio_type
        if duration is not UNSET:
            field_dict["duration"] = duration
        if tags is not UNSET:
            field_dict["tags"] = tags
        if music_album is not UNSET:
            field_dict["musicAlbum"] = music_album
        if audio_isrc is not UNSET:
            field_dict["audioIsrc"] = audio_isrc
        if audio_category is not UNSET:
            field_dict["audioCategory"] = audio_category
        if audio_subcategory is not UNSET:
            field_dict["audioSubcategory"] = audio_subcategory
        if audio_image_asset_id is not UNSET:
            field_dict["audioImageAssetId"] = audio_image_asset_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        title = d.pop("title", UNSET)

        artist = d.pop("artist", UNSET)

        _audio_type = d.pop("audioType", UNSET)
        audio_type: AudioType | Unset
        if isinstance(_audio_type, Unset):
            audio_type = UNSET
        else:
            audio_type = AudioType(_audio_type)

        duration = d.pop("duration", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        music_album = d.pop("musicAlbum", UNSET)

        audio_isrc = d.pop("audioIsrc", UNSET)

        audio_category = d.pop("audioCategory", UNSET)

        audio_subcategory = d.pop("audioSubcategory", UNSET)

        audio_image_asset_id = d.pop("audioImageAssetId", UNSET)

        audio_metadata = cls(
            title=title,
            artist=artist,
            audio_type=audio_type,
            duration=duration,
            tags=tags,
            music_album=music_album,
            audio_isrc=audio_isrc,
            audio_category=audio_category,
            audio_subcategory=audio_subcategory,
            audio_image_asset_id=audio_image_asset_id,
        )

        return audio_metadata
