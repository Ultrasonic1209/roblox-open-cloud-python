from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="RobloxItemConfigurationApiModelsRequestCollectiblesBulkUpdatePayload")


@_attrs_define
class RobloxItemConfigurationApiModelsRequestCollectiblesBulkUpdatePayload:
    """Payload model for bulk updating items."""

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        roblox_item_configuration_api_models_request_collectibles_bulk_update_payload = cls()

        return roblox_item_configuration_api_models_request_collectibles_bulk_update_payload
