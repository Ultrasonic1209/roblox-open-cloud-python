from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_button_action import NotificationButtonAction
    from ..models.notification_button_http_request import NotificationButtonHttpRequest


T = TypeVar("T", bound="NotificationButton")


@_attrs_define
class NotificationButton:
    """An action button displayed with a notification.

    Attributes:
        button_text (str): Text displayed on the button.
        http_request (None | NotificationButtonHttpRequest | Unset): Optional HTTP request sent when the user selects
            the button.
        action (None | NotificationButtonAction | Unset): Optional client action executed when the user selects the
            button.
        success_text (None | str | Unset): Message displayed when the button action succeeds.
        error_text (None | str | Unset): Message displayed when the button action fails.
        timeout_ms (int | Unset): Time in milliseconds before the button action times out.
    """

    button_text: str
    http_request: None | NotificationButtonHttpRequest | Unset = UNSET
    action: None | NotificationButtonAction | Unset = UNSET
    success_text: None | str | Unset = UNSET
    error_text: None | str | Unset = UNSET
    timeout_ms: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_button_action import NotificationButtonAction  # noqa: PLC0415
        from ..models.notification_button_http_request import NotificationButtonHttpRequest  # noqa: PLC0415

        button_text = self.button_text

        http_request: dict[str, Any] | None | Unset
        if isinstance(self.http_request, Unset):
            http_request = UNSET
        elif isinstance(self.http_request, NotificationButtonHttpRequest):
            http_request = self.http_request.to_dict()
        else:
            http_request = self.http_request

        action: dict[str, Any] | None | Unset
        if isinstance(self.action, Unset):
            action = UNSET
        elif isinstance(self.action, NotificationButtonAction):
            action = self.action.to_dict()
        else:
            action = self.action

        success_text: None | str | Unset
        if isinstance(self.success_text, Unset):
            success_text = UNSET
        else:
            success_text = self.success_text

        error_text: None | str | Unset
        if isinstance(self.error_text, Unset):
            error_text = UNSET
        else:
            error_text = self.error_text

        timeout_ms = self.timeout_ms

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "buttonText": button_text,
            }
        )
        if http_request is not UNSET:
            field_dict["httpRequest"] = http_request
        if action is not UNSET:
            field_dict["action"] = action
        if success_text is not UNSET:
            field_dict["successText"] = success_text
        if error_text is not UNSET:
            field_dict["errorText"] = error_text
        if timeout_ms is not UNSET:
            field_dict["timeoutMs"] = timeout_ms

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_button_action import NotificationButtonAction  # noqa: PLC0415
        from ..models.notification_button_http_request import NotificationButtonHttpRequest  # noqa: PLC0415

        d = dict(src_dict)
        button_text = d.pop("buttonText")

        def _parse_http_request(data: object) -> None | NotificationButtonHttpRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                http_request_type_1 = NotificationButtonHttpRequest.from_dict(data)

                return http_request_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotificationButtonHttpRequest | Unset, data)

        http_request = _parse_http_request(d.pop("httpRequest", UNSET))

        def _parse_action(data: object) -> None | NotificationButtonAction | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                action_type_1 = NotificationButtonAction.from_dict(data)

                return action_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotificationButtonAction | Unset, data)

        action = _parse_action(d.pop("action", UNSET))

        def _parse_success_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        success_text = _parse_success_text(d.pop("successText", UNSET))

        def _parse_error_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_text = _parse_error_text(d.pop("errorText", UNSET))

        timeout_ms = d.pop("timeoutMs", UNSET)

        notification_button = cls(
            button_text=button_text,
            http_request=http_request,
            action=action,
            success_text=success_text,
            error_text=error_text,
            timeout_ms=timeout_ms,
        )

        return notification_button
