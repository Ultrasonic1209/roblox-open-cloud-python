from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.webhook_configuration_parameters import WebhookConfigurationParameters


T = TypeVar("T", bound="WebhookConfiguration")


@_attrs_define
class WebhookConfiguration:
    """Webhook configuration

    Attributes:
        webhook_configuration_parameters (WebhookConfigurationParameters): Webhook configuration metadata
        event_types (list[str] | None | Unset): All the events the webhook configuration is subscribed to.
    """

    webhook_configuration_parameters: WebhookConfigurationParameters
    event_types: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        webhook_configuration_parameters = self.webhook_configuration_parameters.to_dict()

        event_types: list[str] | None | Unset
        if isinstance(self.event_types, Unset):
            event_types = UNSET
        elif isinstance(self.event_types, list):
            event_types = self.event_types

        else:
            event_types = self.event_types

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "webhookConfigurationParameters": webhook_configuration_parameters,
            }
        )
        if event_types is not UNSET:
            field_dict["eventTypes"] = event_types

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_configuration_parameters import WebhookConfigurationParameters  # noqa: PLC0415

        d = dict(src_dict)
        webhook_configuration_parameters = WebhookConfigurationParameters.from_dict(
            d.pop("webhookConfigurationParameters")
        )

        def _parse_event_types(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                event_types_type_0 = cast(list[str], data)

                return event_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        event_types = _parse_event_types(d.pop("eventTypes", UNSET))

        webhook_configuration = cls(
            webhook_configuration_parameters=webhook_configuration_parameters,
            event_types=event_types,
        )

        return webhook_configuration
