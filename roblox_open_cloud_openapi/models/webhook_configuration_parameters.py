from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.content_type import ContentType
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookConfigurationParameters")


@_attrs_define
class WebhookConfigurationParameters:
    """Webhook configuration metadata

    Attributes:
        webhook_url (str): Webhook URL where the webhook message is to be received.
        is_enabled (bool): Check if the configuration is enabled or disabled
        name (str): Name of the webhook configuration
        content_type (ContentType): Content type supported for the outgoing webhook message.
        shared_secret (None | str | Unset): Secret used to generate signature.
    """

    webhook_url: str
    is_enabled: bool
    name: str
    content_type: ContentType
    shared_secret: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        webhook_url = self.webhook_url

        is_enabled = self.is_enabled

        name = self.name

        content_type = self.content_type.value

        shared_secret: None | str | Unset
        if isinstance(self.shared_secret, Unset):
            shared_secret = UNSET
        else:
            shared_secret = self.shared_secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "webhookUrl": webhook_url,
                "isEnabled": is_enabled,
                "name": name,
                "contentType": content_type,
            }
        )
        if shared_secret is not UNSET:
            field_dict["sharedSecret"] = shared_secret

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        webhook_url = d.pop("webhookUrl")

        is_enabled = d.pop("isEnabled")

        name = d.pop("name")

        content_type = ContentType(d.pop("contentType"))

        def _parse_shared_secret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shared_secret = _parse_shared_secret(d.pop("sharedSecret", UNSET))

        webhook_configuration_parameters = cls(
            webhook_url=webhook_url,
            is_enabled=is_enabled,
            name=name,
            content_type=content_type,
            shared_secret=shared_secret,
        )

        return webhook_configuration_parameters
