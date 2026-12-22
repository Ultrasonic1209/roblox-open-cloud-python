from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.audience_reach_notice_key_enum import AudienceReachNoticeKeyEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.audience_reach_notice_key_enum_notice_metadata_type_0 import (
        AudienceReachNoticeKeyEnumNoticeMetadataType0,
    )


T = TypeVar("T", bound="AudienceReachNoticeKeyEnumNotice")


@_attrs_define
class AudienceReachNoticeKeyEnumNotice:
    """A notice to surface to a creator, with optional metadata.

    Attributes:
        key (AudienceReachNoticeKeyEnum):
        metadata (AudienceReachNoticeKeyEnumNoticeMetadataType0 | None | Unset): Optional notice-specific metadata.
            Omitted from serialization when unused.
    """

    key: AudienceReachNoticeKeyEnum
    metadata: AudienceReachNoticeKeyEnumNoticeMetadataType0 | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.audience_reach_notice_key_enum_notice_metadata_type_0 import (
            AudienceReachNoticeKeyEnumNoticeMetadataType0,  # noqa: PLC0415
        )

        key = self.key.value

        metadata: dict[str, Any] | None | Unset
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, AudienceReachNoticeKeyEnumNoticeMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
            }
        )
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audience_reach_notice_key_enum_notice_metadata_type_0 import (
            AudienceReachNoticeKeyEnumNoticeMetadataType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        key = AudienceReachNoticeKeyEnum(d.pop("key"))

        def _parse_metadata(data: object) -> AudienceReachNoticeKeyEnumNoticeMetadataType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = AudienceReachNoticeKeyEnumNoticeMetadataType0.from_dict(data)

                return metadata_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AudienceReachNoticeKeyEnumNoticeMetadataType0 | None | Unset, data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        audience_reach_notice_key_enum_notice = cls(
            key=key,
            metadata=metadata,
        )

        return audience_reach_notice_key_enum_notice
