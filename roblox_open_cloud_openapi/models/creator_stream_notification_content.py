from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.target_type import TargetType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_button import NotificationButton


T = TypeVar("T", bound="CreatorStreamNotificationContent")


@_attrs_define
class CreatorStreamNotificationContent:
    """Content displayed for a creator notification.

    Attributes:
        title (str): Title for the notification.
        body (str): Body of the notification.
        target_id (str): ID of the resource associated with the notification.
        target_type (TargetType): Target type
        click_action (str): URL opened when the user selects the notification.
        buttons (list[NotificationButton] | None | Unset): Optional actions displayed with the notification.
    """

    title: str
    body: str
    target_id: str
    target_type: TargetType
    click_action: str
    buttons: list[NotificationButton] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        body = self.body

        target_id = self.target_id

        target_type = self.target_type.value

        click_action = self.click_action

        buttons: list[dict[str, Any]] | None | Unset
        if isinstance(self.buttons, Unset):
            buttons = UNSET
        elif isinstance(self.buttons, list):
            buttons = []
            for buttons_type_0_item_data in self.buttons:
                buttons_type_0_item = buttons_type_0_item_data.to_dict()
                buttons.append(buttons_type_0_item)

        else:
            buttons = self.buttons

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "title": title,
                "body": body,
                "targetId": target_id,
                "targetType": target_type,
                "clickAction": click_action,
            }
        )
        if buttons is not UNSET:
            field_dict["buttons"] = buttons

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_button import NotificationButton  # noqa: PLC0415

        d = dict(src_dict)
        title = d.pop("title")

        body = d.pop("body")

        target_id = d.pop("targetId")

        target_type = TargetType(d.pop("targetType"))

        click_action = d.pop("clickAction")

        def _parse_buttons(data: object) -> list[NotificationButton] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                buttons_type_0 = []
                _buttons_type_0 = data
                for buttons_type_0_item_data in _buttons_type_0:
                    buttons_type_0_item = NotificationButton.from_dict(buttons_type_0_item_data)

                    buttons_type_0.append(buttons_type_0_item)

                return buttons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[NotificationButton] | None | Unset, data)

        buttons = _parse_buttons(d.pop("buttons", UNSET))

        creator_stream_notification_content = cls(
            title=title,
            body=body,
            target_id=target_id,
            target_type=target_type,
            click_action=click_action,
            buttons=buttons,
        )

        return creator_stream_notification_content
