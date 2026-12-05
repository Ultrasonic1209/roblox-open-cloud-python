from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_item_configuration_api_target_model import RobloxItemConfigurationApiTargetModel


T = TypeVar("T", bound="RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest")


@_attrs_define
class RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest:
    """Request model for POST v1/items/categories/batch.

    Attributes:
        targets (list[RobloxItemConfigurationApiTargetModel] | Unset): The items to get categories for. Targets that are
            not assets or bundles are ignored.
    """

    targets: list[RobloxItemConfigurationApiTargetModel] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        targets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.targets, Unset):
            targets = []
            for targets_item_data in self.targets:
                targets_item = targets_item_data.to_dict()
                targets.append(targets_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if targets is not UNSET:
            field_dict["targets"] = targets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_item_configuration_api_target_model import RobloxItemConfigurationApiTargetModel  # noqa: PLC0415

        d = dict(src_dict)
        _targets = d.pop("targets", UNSET)
        targets: list[RobloxItemConfigurationApiTargetModel] | Unset = UNSET
        if _targets is not UNSET:
            targets = []
            for targets_item_data in _targets:
                targets_item = RobloxItemConfigurationApiTargetModel.from_dict(targets_item_data)

                targets.append(targets_item)

        roblox_item_configuration_api_models_request_batch_get_item_categories_request = cls(
            targets=targets,
        )

        return roblox_item_configuration_api_models_request_batch_get_item_categories_request
