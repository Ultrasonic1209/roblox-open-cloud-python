from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.child_assets_mode import ChildAssetsMode
from ..models.roblox_assets_management_assets_upload_api_asset_version_state import (
    RobloxAssetsManagementAssetsUploadApiAssetVersionState,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ChangeAssetVersionStateRequest")


@_attrs_define
class ChangeAssetVersionStateRequest:
    """Request body for Roblox.AssetsManagement.AssetsUploadApi.ChangeAssetVersionStateOperation
    (POST /v1/assets/{assetId}/versions/{versionNumber}:changeState). The asset and version to transition are
    identified by the resource path; this body carries only the intended state and child-asset options.

        Attributes:
            intended_version_state (RobloxAssetsManagementAssetsUploadApiAssetVersionState): The intended asset version
                state to transition to
                (POST /v1/assets/{assetId}/versions/{versionNumber}:changeState).
                Serialized as a string on the wire (e.g. "ASSET_VERSION_STATE_PUBLISHED"),
                matching the Open Cloud AssetVersionState enum value names. Maps to
                `Roblox.Assetscore.Shared.V1.AssetVersionState`.
            child_assets_mode (ChildAssetsMode | Unset): Controls how the state change is applied to child assets of a
                composite asset.
                Serialized as a string on the wire (e.g. "CHILD_ASSETS_MODE_PROPAGATE_AND_WAIT"),
                matching the Open Cloud ChildAssetsMode enum value names.
    """

    intended_version_state: RobloxAssetsManagementAssetsUploadApiAssetVersionState
    child_assets_mode: ChildAssetsMode | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        intended_version_state = self.intended_version_state.value

        child_assets_mode: str | Unset = UNSET
        if not isinstance(self.child_assets_mode, Unset):
            child_assets_mode = self.child_assets_mode.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "intendedVersionState": intended_version_state,
            }
        )
        if child_assets_mode is not UNSET:
            field_dict["childAssetsMode"] = child_assets_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        intended_version_state = RobloxAssetsManagementAssetsUploadApiAssetVersionState(d.pop("intendedVersionState"))

        _child_assets_mode = d.pop("childAssetsMode", UNSET)
        child_assets_mode: ChildAssetsMode | Unset
        if isinstance(_child_assets_mode, Unset):
            child_assets_mode = UNSET
        else:
            child_assets_mode = ChildAssetsMode(_child_assets_mode)

        change_asset_version_state_request = cls(
            intended_version_state=intended_version_state,
            child_assets_mode=child_assets_mode,
        )

        return change_asset_version_state_request
