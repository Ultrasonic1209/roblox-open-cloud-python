from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scheduled_notification_join_experience import ScheduledNotificationJoinExperience
    from ..models.scheduled_notification_payload_parameters_type_0 import ScheduledNotificationPayloadParametersType0


T = TypeVar("T", bound="ScheduledNotificationPayload")


@_attrs_define
class ScheduledNotificationPayload:
    """
    Attributes:
        message_id (None | str | Unset):
        parameters (None | ScheduledNotificationPayloadParametersType0 | Unset):
        join_experience (None | ScheduledNotificationJoinExperience | Unset):
        place (None | str | Unset):
    """

    message_id: None | str | Unset = UNSET
    parameters: None | ScheduledNotificationPayloadParametersType0 | Unset = UNSET
    join_experience: None | ScheduledNotificationJoinExperience | Unset = UNSET
    place: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.scheduled_notification_join_experience import ScheduledNotificationJoinExperience  # noqa: PLC0415
        from ..models.scheduled_notification_payload_parameters_type_0 import (
            ScheduledNotificationPayloadParametersType0,  # noqa: PLC0415
        )

        message_id: None | str | Unset
        if isinstance(self.message_id, Unset):
            message_id = UNSET
        else:
            message_id = self.message_id

        parameters: dict[str, Any] | None | Unset
        if isinstance(self.parameters, Unset):
            parameters = UNSET
        elif isinstance(self.parameters, ScheduledNotificationPayloadParametersType0):
            parameters = self.parameters.to_dict()
        else:
            parameters = self.parameters

        join_experience: dict[str, Any] | None | Unset
        if isinstance(self.join_experience, Unset):
            join_experience = UNSET
        elif isinstance(self.join_experience, ScheduledNotificationJoinExperience):
            join_experience = self.join_experience.to_dict()
        else:
            join_experience = self.join_experience

        place: None | str | Unset
        if isinstance(self.place, Unset):
            place = UNSET
        else:
            place = self.place

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if join_experience is not UNSET:
            field_dict["joinExperience"] = join_experience
        if place is not UNSET:
            field_dict["place"] = place

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scheduled_notification_join_experience import ScheduledNotificationJoinExperience  # noqa: PLC0415
        from ..models.scheduled_notification_payload_parameters_type_0 import (
            ScheduledNotificationPayloadParametersType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_message_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message_id = _parse_message_id(d.pop("messageId", UNSET))

        def _parse_parameters(data: object) -> None | ScheduledNotificationPayloadParametersType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                parameters_type_0 = ScheduledNotificationPayloadParametersType0.from_dict(data)

                return parameters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ScheduledNotificationPayloadParametersType0 | Unset, data)

        parameters = _parse_parameters(d.pop("parameters", UNSET))

        def _parse_join_experience(data: object) -> None | ScheduledNotificationJoinExperience | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                join_experience_type_1 = ScheduledNotificationJoinExperience.from_dict(data)

                return join_experience_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ScheduledNotificationJoinExperience | Unset, data)

        join_experience = _parse_join_experience(d.pop("joinExperience", UNSET))

        def _parse_place(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        place = _parse_place(d.pop("place", UNSET))

        scheduled_notification_payload = cls(
            message_id=message_id,
            parameters=parameters,
            join_experience=join_experience,
            place=place,
        )

        return scheduled_notification_payload
