from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.localization_feedback_message import LocalizationFeedbackMessage


T = TypeVar("T", bound="CreateLocalizationFeedbackRequest")


@_attrs_define
class CreateLocalizationFeedbackRequest:
    """Request for M:FeedbackApi.Controllers.FeedbackIngestionController.CreateLocalizationFeedback(FeedbackApi.Models.Requ
    ests.CreateLocalizationFeedbackRequest,System.Threading.CancellationToken)

        Attributes:
            localization_feedback (LocalizationFeedbackMessage):
    """

    localization_feedback: LocalizationFeedbackMessage

    def to_dict(self) -> dict[str, Any]:
        localization_feedback = self.localization_feedback.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "localizationFeedback": localization_feedback,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.localization_feedback_message import LocalizationFeedbackMessage  # noqa: PLC0415

        d = dict(src_dict)
        localization_feedback = LocalizationFeedbackMessage.from_dict(d.pop("localizationFeedback"))

        create_localization_feedback_request = cls(
            localization_feedback=localization_feedback,
        )

        return create_localization_feedback_request
