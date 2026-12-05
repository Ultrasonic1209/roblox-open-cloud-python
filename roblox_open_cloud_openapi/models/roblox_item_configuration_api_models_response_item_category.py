from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_item_configuration_api_models_response_category_node import (
        RobloxItemConfigurationApiModelsResponseCategoryNode,
    )
    from ..models.roblox_item_configuration_api_target_model import RobloxItemConfigurationApiTargetModel


T = TypeVar("T", bound="RobloxItemConfigurationApiModelsResponseItemCategory")


@_attrs_define
class RobloxItemConfigurationApiModelsResponseItemCategory:
    """An item paired with the category it is assigned to.

    Attributes:
        target (RobloxItemConfigurationApiTargetModel | Unset): An item target model.
        category (RobloxItemConfigurationApiModelsResponseCategoryNode | Unset): A single node in the category hierarchy
            returned by Roblox.ItemConfiguration.Api.Models.Response.GetCategoriesResponse.
    """

    target: RobloxItemConfigurationApiTargetModel | Unset = UNSET
    category: RobloxItemConfigurationApiModelsResponseCategoryNode | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target, Unset):
            target = self.target.to_dict()

        category: dict[str, Any] | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if target is not UNSET:
            field_dict["target"] = target
        if category is not UNSET:
            field_dict["category"] = category

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_item_configuration_api_models_response_category_node import (
            RobloxItemConfigurationApiModelsResponseCategoryNode,  # noqa: PLC0415
        )
        from ..models.roblox_item_configuration_api_target_model import RobloxItemConfigurationApiTargetModel  # noqa: PLC0415

        d = dict(src_dict)
        _target = d.pop("target", UNSET)
        target: RobloxItemConfigurationApiTargetModel | Unset
        if isinstance(_target, Unset):
            target = UNSET
        else:
            target = RobloxItemConfigurationApiTargetModel.from_dict(_target)

        _category = d.pop("category", UNSET)
        category: RobloxItemConfigurationApiModelsResponseCategoryNode | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = RobloxItemConfigurationApiModelsResponseCategoryNode.from_dict(_category)

        roblox_item_configuration_api_models_response_item_category = cls(
            target=target,
            category=category,
        )

        return roblox_item_configuration_api_models_response_item_category
