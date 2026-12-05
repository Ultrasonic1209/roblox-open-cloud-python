from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.child_access_reason import ChildAccessReason
from ..models.creator_asset_tooling_api_asset_type import CreatorAssetToolingApiAssetType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AssetDependenciesChildFilter")


@_attrs_define
class AssetDependenciesChildFilter:
    """Filter for the paginated GetAssetDependencies endpoint.
    At most one field should be set per request.

        Attributes:
            child_asset_type (CreatorAssetToolingApiAssetType | None | Unset): Filter dependencies by the child asset type.
            child_access_reason (ChildAccessReason | None | Unset): Filter dependencies by the child access reason.
    """

    child_asset_type: CreatorAssetToolingApiAssetType | None | Unset = UNSET
    child_access_reason: ChildAccessReason | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        child_asset_type: None | str | Unset
        if isinstance(self.child_asset_type, Unset):
            child_asset_type = UNSET
        elif isinstance(self.child_asset_type, CreatorAssetToolingApiAssetType):
            child_asset_type = self.child_asset_type.value
        else:
            child_asset_type = self.child_asset_type

        child_access_reason: None | str | Unset
        if isinstance(self.child_access_reason, Unset):
            child_access_reason = UNSET
        elif isinstance(self.child_access_reason, ChildAccessReason):
            child_access_reason = self.child_access_reason.value
        else:
            child_access_reason = self.child_access_reason

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if child_asset_type is not UNSET:
            field_dict["childAssetType"] = child_asset_type
        if child_access_reason is not UNSET:
            field_dict["childAccessReason"] = child_access_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_child_asset_type(data: object) -> CreatorAssetToolingApiAssetType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                child_asset_type_type_1 = CreatorAssetToolingApiAssetType(data)

                return child_asset_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreatorAssetToolingApiAssetType | None | Unset, data)

        child_asset_type = _parse_child_asset_type(d.pop("childAssetType", UNSET))

        def _parse_child_access_reason(data: object) -> ChildAccessReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                child_access_reason_type_1 = ChildAccessReason(data)

                return child_access_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChildAccessReason | None | Unset, data)

        child_access_reason = _parse_child_access_reason(d.pop("childAccessReason", UNSET))

        asset_dependencies_child_filter = cls(
            child_asset_type=child_asset_type,
            child_access_reason=child_access_reason,
        )

        return asset_dependencies_child_filter
