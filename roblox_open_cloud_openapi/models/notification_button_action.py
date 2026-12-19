from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_button_action_parameters_type_0 import NotificationButtonActionParametersType0


T = TypeVar("T", bound="NotificationButtonAction")


@_attrs_define
class NotificationButtonAction:
    """A client action executed when the user selects a notification button.

    Attributes:
        action_type (str): Type of client action to execute.
        parameters (None | NotificationButtonActionParametersType0 | Unset): Values required by the selected action
            type.
    """

    action_type: str
    parameters: None | NotificationButtonActionParametersType0 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_button_action_parameters_type_0 import NotificationButtonActionParametersType0  # noqa: PLC0415

        action_type = self.action_type

        parameters: dict[str, Any] | None | Unset
        if isinstance(self.parameters, Unset):
            parameters = UNSET
        elif isinstance(self.parameters, NotificationButtonActionParametersType0):
            parameters = self.parameters.to_dict()
        else:
            parameters = self.parameters

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "actionType": action_type,
            }
        )
        if parameters is not UNSET:
            field_dict["parameters"] = parameters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_button_action_parameters_type_0 import NotificationButtonActionParametersType0  # noqa: PLC0415

        d = dict(src_dict)
        action_type = d.pop("actionType")

        def _parse_parameters(data: object) -> None | NotificationButtonActionParametersType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parameters_type_0 = NotificationButtonActionParametersType0.from_dict(data)

                return parameters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotificationButtonActionParametersType0 | Unset, data)

        parameters = _parse_parameters(d.pop("parameters", UNSET))

        notification_button_action = cls(
            action_type=action_type,
            parameters=parameters,
        )

        return notification_button_action
