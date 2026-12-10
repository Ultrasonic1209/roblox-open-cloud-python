from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="HomeSwimlaneRefType0")


@_attrs_define
class HomeSwimlaneRefType0:
    """A reference to a curated swimlane row by name.

    Attributes:
        name (None | str | Unset): The swimlane identifier (e.g. `trending`, `priced`).
        display_name (None | str | Unset): Human-readable row title. Localized server-side via the same
            `HomeView.*` keys as v1 home sections when a translation exists;
            otherwise the authored value is returned as-is.
        override_category_path (None | str | Unset): Optional override for the parent node's `categoryPath` when
            resolving
            this swimlane's search scope (e.g. root-level Model swimlanes use
            `models` instead of inheriting the synthetic root).
        category_path (None | str | Unset): The resolved effective `categoryPath` for this swimlane.
    """

    name: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    override_category_path: None | str | Unset = UNSET
    category_path: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        override_category_path: None | str | Unset
        if isinstance(self.override_category_path, Unset):
            override_category_path = UNSET
        else:
            override_category_path = self.override_category_path

        category_path: None | str | Unset
        if isinstance(self.category_path, Unset):
            category_path = UNSET
        else:
            category_path = self.category_path

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if override_category_path is not UNSET:
            field_dict["overrideCategoryPath"] = override_category_path
        if category_path is not UNSET:
            field_dict["categoryPath"] = category_path

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))

        def _parse_override_category_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        override_category_path = _parse_override_category_path(d.pop("overrideCategoryPath", UNSET))

        def _parse_category_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_path = _parse_category_path(d.pop("categoryPath", UNSET))

        home_swimlane_ref_type_0 = cls(
            name=name,
            display_name=display_name,
            override_category_path=override_category_path,
            category_path=category_path,
        )

        return home_swimlane_ref_type_0
