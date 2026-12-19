from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.language_or_locale_oneof_case import LanguageOrLocaleOneofCase
from ..models.reason_type import ReasonType
from ..models.target_oneof_case import TargetOneofCase
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_content import FeedbackContent
    from ..models.feedback_target import FeedbackTarget


T = TypeVar("T", bound="LocalizationFeedbackMessage")


@_attrs_define
class LocalizationFeedbackMessage:
    """
    Attributes:
        feedback_target (FeedbackTarget | None | Unset):
        language (None | str | Unset):
        locale (None | str | Unset):
        reason_type (ReasonType | Unset):
        suggestion (FeedbackContent | None | Unset):
        comments (None | str | Unset):
        target_case (TargetOneofCase | Unset):
        language_or_locale_case (LanguageOrLocaleOneofCase | Unset):
    """

    feedback_target: FeedbackTarget | None | Unset = UNSET
    language: None | str | Unset = UNSET
    locale: None | str | Unset = UNSET
    reason_type: ReasonType | Unset = UNSET
    suggestion: FeedbackContent | None | Unset = UNSET
    comments: None | str | Unset = UNSET
    target_case: TargetOneofCase | Unset = UNSET
    language_or_locale_case: LanguageOrLocaleOneofCase | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.feedback_content import FeedbackContent  # noqa: PLC0415
        from ..models.feedback_target import FeedbackTarget  # noqa: PLC0415

        feedback_target: dict[str, Any] | None | Unset
        if isinstance(self.feedback_target, Unset):
            feedback_target = UNSET
        elif isinstance(self.feedback_target, FeedbackTarget):
            feedback_target = self.feedback_target.to_dict()
        else:
            feedback_target = self.feedback_target

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

        locale: None | str | Unset
        if isinstance(self.locale, Unset):
            locale = UNSET
        else:
            locale = self.locale

        reason_type: int | Unset = UNSET
        if not isinstance(self.reason_type, Unset):
            reason_type = self.reason_type.value

        suggestion: dict[str, Any] | None | Unset
        if isinstance(self.suggestion, Unset):
            suggestion = UNSET
        elif isinstance(self.suggestion, FeedbackContent):
            suggestion = self.suggestion.to_dict()
        else:
            suggestion = self.suggestion

        comments: None | str | Unset
        if isinstance(self.comments, Unset):
            comments = UNSET
        else:
            comments = self.comments

        target_case: int | Unset = UNSET
        if not isinstance(self.target_case, Unset):
            target_case = self.target_case.value

        language_or_locale_case: int | Unset = UNSET
        if not isinstance(self.language_or_locale_case, Unset):
            language_or_locale_case = self.language_or_locale_case.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if feedback_target is not UNSET:
            field_dict["feedbackTarget"] = feedback_target
        if language is not UNSET:
            field_dict["language"] = language
        if locale is not UNSET:
            field_dict["locale"] = locale
        if reason_type is not UNSET:
            field_dict["reasonType"] = reason_type
        if suggestion is not UNSET:
            field_dict["suggestion"] = suggestion
        if comments is not UNSET:
            field_dict["comments"] = comments
        if target_case is not UNSET:
            field_dict["targetCase"] = target_case
        if language_or_locale_case is not UNSET:
            field_dict["languageOrLocaleCase"] = language_or_locale_case

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.feedback_content import FeedbackContent  # noqa: PLC0415
        from ..models.feedback_target import FeedbackTarget  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_feedback_target(data: object) -> FeedbackTarget | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                feedback_target_type_1 = FeedbackTarget.from_dict(data)

                return feedback_target_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FeedbackTarget | None | Unset, data)

        feedback_target = _parse_feedback_target(d.pop("feedbackTarget", UNSET))

        def _parse_language(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        language = _parse_language(d.pop("language", UNSET))

        def _parse_locale(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locale = _parse_locale(d.pop("locale", UNSET))

        _reason_type = d.pop("reasonType", UNSET)
        reason_type: ReasonType | Unset
        if isinstance(_reason_type, Unset):
            reason_type = UNSET
        else:
            reason_type = ReasonType(_reason_type)

        def _parse_suggestion(data: object) -> FeedbackContent | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                suggestion_type_1 = FeedbackContent.from_dict(data)

                return suggestion_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FeedbackContent | None | Unset, data)

        suggestion = _parse_suggestion(d.pop("suggestion", UNSET))

        def _parse_comments(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comments = _parse_comments(d.pop("comments", UNSET))

        _target_case = d.pop("targetCase", UNSET)
        target_case: TargetOneofCase | Unset
        if isinstance(_target_case, Unset):
            target_case = UNSET
        else:
            target_case = TargetOneofCase(_target_case)

        _language_or_locale_case = d.pop("languageOrLocaleCase", UNSET)
        language_or_locale_case: LanguageOrLocaleOneofCase | Unset
        if isinstance(_language_or_locale_case, Unset):
            language_or_locale_case = UNSET
        else:
            language_or_locale_case = LanguageOrLocaleOneofCase(_language_or_locale_case)

        localization_feedback_message = cls(
            feedback_target=feedback_target,
            language=language,
            locale=locale,
            reason_type=reason_type,
            suggestion=suggestion,
            comments=comments,
            target_case=target_case,
            language_or_locale_case=language_or_locale_case,
        )

        return localization_feedback_message
