from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.webhook_configuration_response import WebhookConfigurationResponse


T = TypeVar("T", bound="GetWebhookConfigurationsByTargetIdResponse")


@_attrs_define
class GetWebhookConfigurationsByTargetIdResponse:
    """Model to represent the response for get call

    Attributes:
        webhook_configurations (list[WebhookConfigurationResponse]): List of all the webhook configuration.
    """

    webhook_configurations: list[WebhookConfigurationResponse]

    def to_dict(self) -> dict[str, Any]:
        webhook_configurations = []
        for webhook_configurations_item_data in self.webhook_configurations:
            webhook_configurations_item = webhook_configurations_item_data.to_dict()
            webhook_configurations.append(webhook_configurations_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "webhookConfigurations": webhook_configurations,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_configuration_response import WebhookConfigurationResponse  # noqa: PLC0415

        d = dict(src_dict)
        webhook_configurations = []
        _webhook_configurations = d.pop("webhookConfigurations")
        for webhook_configurations_item_data in _webhook_configurations:
            webhook_configurations_item = WebhookConfigurationResponse.from_dict(webhook_configurations_item_data)

            webhook_configurations.append(webhook_configurations_item)

        get_webhook_configurations_by_target_id_response = cls(
            webhook_configurations=webhook_configurations,
        )

        return get_webhook_configurations_by_target_id_response
