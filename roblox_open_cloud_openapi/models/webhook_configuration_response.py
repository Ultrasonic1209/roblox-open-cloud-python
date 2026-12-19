from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.webhook_configuration import WebhookConfiguration


T = TypeVar("T", bound="WebhookConfigurationResponse")


@_attrs_define
class WebhookConfigurationResponse:
    """Contains the webhook configuration details along with webhook configuration id.

    Attributes:
        webhook_configuration (WebhookConfiguration): Webhook configuration
        webhook_configuration_id (str): Webhook configuration id
    """

    webhook_configuration: WebhookConfiguration
    webhook_configuration_id: str

    def to_dict(self) -> dict[str, Any]:
        webhook_configuration = self.webhook_configuration.to_dict()

        webhook_configuration_id = self.webhook_configuration_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "webhookConfiguration": webhook_configuration,
                "webhookConfigurationId": webhook_configuration_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_configuration import WebhookConfiguration  # noqa: PLC0415

        d = dict(src_dict)
        webhook_configuration = WebhookConfiguration.from_dict(d.pop("webhookConfiguration"))

        webhook_configuration_id = d.pop("webhookConfigurationId")

        webhook_configuration_response = cls(
            webhook_configuration=webhook_configuration,
            webhook_configuration_id=webhook_configuration_id,
        )

        return webhook_configuration_response
