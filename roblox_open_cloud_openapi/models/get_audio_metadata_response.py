from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audio_metadata_result import AudioMetadataResult


T = TypeVar("T", bound="GetAudioMetadataResponse")


@_attrs_define
class GetAudioMetadataResponse:
    """
    Attributes:
        audio_metadata_results (list[AudioMetadataResult] | Unset):
    """

    audio_metadata_results: list[AudioMetadataResult] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        audio_metadata_results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.audio_metadata_results, Unset):
            audio_metadata_results = []
            for audio_metadata_results_item_data in self.audio_metadata_results:
                audio_metadata_results_item = audio_metadata_results_item_data.to_dict()
                audio_metadata_results.append(audio_metadata_results_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if audio_metadata_results is not UNSET:
            field_dict["audioMetadataResults"] = audio_metadata_results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audio_metadata_result import AudioMetadataResult  # noqa: PLC0415

        d = dict(src_dict)
        _audio_metadata_results = d.pop("audioMetadataResults", UNSET)
        audio_metadata_results: list[AudioMetadataResult] | Unset = UNSET
        if _audio_metadata_results is not UNSET:
            audio_metadata_results = []
            for audio_metadata_results_item_data in _audio_metadata_results:
                audio_metadata_results_item = AudioMetadataResult.from_dict(audio_metadata_results_item_data)

                audio_metadata_results.append(audio_metadata_results_item)

        get_audio_metadata_response = cls(
            audio_metadata_results=audio_metadata_results,
        )

        return get_audio_metadata_response
