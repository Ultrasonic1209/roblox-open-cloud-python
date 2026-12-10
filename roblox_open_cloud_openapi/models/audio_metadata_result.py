from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.result_status import ResultStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audio_metadata import AudioMetadata


T = TypeVar("T", bound="AudioMetadataResult")


@_attrs_define
class AudioMetadataResult:
    """
    Attributes:
        asset_id (int | Unset):
        result_status (ResultStatus | Unset):
        audio_metadata (AudioMetadata | Unset):
    """

    asset_id: int | Unset = UNSET
    result_status: ResultStatus | Unset = UNSET
    audio_metadata: AudioMetadata | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        result_status: str | Unset = UNSET
        if not isinstance(self.result_status, Unset):
            result_status = self.result_status.value

        audio_metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.audio_metadata, Unset):
            audio_metadata = self.audio_metadata.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if result_status is not UNSET:
            field_dict["resultStatus"] = result_status
        if audio_metadata is not UNSET:
            field_dict["audioMetadata"] = audio_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audio_metadata import AudioMetadata  # noqa: PLC0415

        d = dict(src_dict)
        asset_id = d.pop("assetId", UNSET)

        _result_status = d.pop("resultStatus", UNSET)
        result_status: ResultStatus | Unset
        if isinstance(_result_status, Unset):
            result_status = UNSET
        else:
            result_status = ResultStatus(_result_status)

        _audio_metadata = d.pop("audioMetadata", UNSET)
        audio_metadata: AudioMetadata | Unset
        if isinstance(_audio_metadata, Unset):
            audio_metadata = UNSET
        else:
            audio_metadata = AudioMetadata.from_dict(_audio_metadata)

        audio_metadata_result = cls(
            asset_id=asset_id,
            result_status=result_status,
            audio_metadata=audio_metadata,
        )

        return audio_metadata_result
