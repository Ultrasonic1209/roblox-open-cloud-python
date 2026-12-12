from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ThumbnailSignalResult")


@_attrs_define
class ThumbnailSignalResult:
    """
    Attributes:
        is_authentic_video (bool | None | Unset):
    """

    is_authentic_video: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_authentic_video: bool | None | Unset
        if isinstance(self.is_authentic_video, Unset):
            is_authentic_video = UNSET
        else:
            is_authentic_video = self.is_authentic_video

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_authentic_video is not UNSET:
            field_dict["isAuthenticVideo"] = is_authentic_video

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_is_authentic_video(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_authentic_video = _parse_is_authentic_video(d.pop("isAuthenticVideo", UNSET))

        thumbnail_signal_result = cls(
            is_authentic_video=is_authentic_video,
        )

        return thumbnail_signal_result
