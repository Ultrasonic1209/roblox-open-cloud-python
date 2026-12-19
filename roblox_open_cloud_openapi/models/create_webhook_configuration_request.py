from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.webhook_configuration import WebhookConfiguration


T = TypeVar("T", bound="CreateWebhookConfigurationRequest")


@_attrs_define
class CreateWebhookConfigurationRequest:
    """Request for creating webhook configuration.

    Attributes:
        webhook_configuration (WebhookConfiguration): Webhook configuration
    """

    webhook_configuration: WebhookConfiguration

    def to_dict(self) -> dict[str, Any]:
        webhook_configuration = self.webhook_configuration.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "webhookConfiguration": webhook_configuration,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.webhook_configuration import WebhookConfiguration  # noqa: PLC0415

        d = dict(src_dict)
        webhook_configuration = WebhookConfiguration.from_dict(d.pop("webhookConfiguration"))

        create_webhook_configuration_request = cls(
            webhook_configuration=webhook_configuration,
        )

        return create_webhook_configuration_request
