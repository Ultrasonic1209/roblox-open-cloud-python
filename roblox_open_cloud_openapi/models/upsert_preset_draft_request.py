from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.preset_category_input import PresetCategoryInput


T = TypeVar("T", bound="UpsertPresetDraftRequest")


@_attrs_define
class UpsertPresetDraftRequest:
    """UpsertPresetDraftRequest carries a full-replace draft preset configuration for a universe.

    Attributes:
        universe_id (int | Unset):
        categories (list[PresetCategoryInput] | None | Unset):
    """

    universe_id: int | Unset = UNSET
    categories: list[PresetCategoryInput] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        categories: list[dict[str, Any]] | None | Unset
        if isinstance(self.categories, Unset):
            categories = UNSET
        elif isinstance(self.categories, list):
            categories = []
            for categories_type_0_item_data in self.categories:
                categories_type_0_item = categories_type_0_item_data.to_dict()
                categories.append(categories_type_0_item)

        else:
            categories = self.categories

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if categories is not UNSET:
            field_dict["categories"] = categories

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preset_category_input import PresetCategoryInput  # noqa: PLC0415

        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        def _parse_categories(data: object) -> list[PresetCategoryInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                categories_type_0 = []
                _categories_type_0 = data
                for categories_type_0_item_data in _categories_type_0:
                    categories_type_0_item = PresetCategoryInput.from_dict(categories_type_0_item_data)

                    categories_type_0.append(categories_type_0_item)

                return categories_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PresetCategoryInput] | None | Unset, data)

        categories = _parse_categories(d.pop("categories", UNSET))

        upsert_preset_draft_request = cls(
            universe_id=universe_id,
            categories=categories,
        )

        return upsert_preset_draft_request
