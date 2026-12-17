from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AddOrReplaceSymbolicLinksInPlaceRequest")


@_attrs_define
class AddOrReplaceSymbolicLinksInPlaceRequest:
    """Request model to add / replace symbolic links in a place.

    Attributes:
        asset_ids (list[int] | None | Unset): Asset IDs of packages to replace ones in a place.
    """

    asset_ids: list[int] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        asset_ids: list[int] | None | Unset
        if isinstance(self.asset_ids, Unset):
            asset_ids = UNSET
        elif isinstance(self.asset_ids, list):
            asset_ids = self.asset_ids

        else:
            asset_ids = self.asset_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if asset_ids is not UNSET:
            field_dict["assetIds"] = asset_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_asset_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                asset_ids_type_0 = cast(list[int], data)

                return asset_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        asset_ids = _parse_asset_ids(d.pop("assetIds", UNSET))

        add_or_replace_symbolic_links_in_place_request = cls(
            asset_ids=asset_ids,
        )

        return add_or_replace_symbolic_links_in_place_request
