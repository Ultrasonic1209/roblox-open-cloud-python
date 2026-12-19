from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_content import FeedbackContent
    from ..models.service_source import ServiceSource


T = TypeVar("T", bound="FeedbackTarget")


@_attrs_define
class FeedbackTarget:
    """
    Attributes:
        service_source (None | ServiceSource | Unset):
        source (FeedbackContent | None | Unset):
        translation (FeedbackContent | None | Unset):
    """

    service_source: None | ServiceSource | Unset = UNSET
    source: FeedbackContent | None | Unset = UNSET
    translation: FeedbackContent | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.feedback_content import FeedbackContent  # noqa: PLC0415
        from ..models.service_source import ServiceSource  # noqa: PLC0415

        service_source: dict[str, Any] | None | Unset
        if isinstance(self.service_source, Unset):
            service_source = UNSET
        elif isinstance(self.service_source, ServiceSource):
            service_source = self.service_source.to_dict()
        else:
            service_source = self.service_source

        source: dict[str, Any] | None | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, FeedbackContent):
            source = self.source.to_dict()
        else:
            source = self.source

        translation: dict[str, Any] | None | Unset
        if isinstance(self.translation, Unset):
            translation = UNSET
        elif isinstance(self.translation, FeedbackContent):
            translation = self.translation.to_dict()
        else:
            translation = self.translation

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if service_source is not UNSET:
            field_dict["serviceSource"] = service_source
        if source is not UNSET:
            field_dict["source"] = source
        if translation is not UNSET:
            field_dict["translation"] = translation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.feedback_content import FeedbackContent  # noqa: PLC0415
        from ..models.service_source import ServiceSource  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_service_source(data: object) -> None | ServiceSource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                service_source_type_1 = ServiceSource.from_dict(data)

                return service_source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ServiceSource | Unset, data)

        service_source = _parse_service_source(d.pop("serviceSource", UNSET))

        def _parse_source(data: object) -> FeedbackContent | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_type_1 = FeedbackContent.from_dict(data)

                return source_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FeedbackContent | None | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        def _parse_translation(data: object) -> FeedbackContent | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                translation_type_1 = FeedbackContent.from_dict(data)

                return translation_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FeedbackContent | None | Unset, data)

        translation = _parse_translation(d.pop("translation", UNSET))

        feedback_target = cls(
            service_source=service_source,
            source=source,
            translation=translation,
        )

        return feedback_target
