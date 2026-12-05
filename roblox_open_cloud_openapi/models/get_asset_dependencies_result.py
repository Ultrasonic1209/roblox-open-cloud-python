from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.access_status import AccessStatus
from ..models.child_access_reason import ChildAccessReason
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_details import AssetDetails


T = TypeVar("T", bound="GetAssetDependenciesResult")


@_attrs_define
class GetAssetDependenciesResult:
    """Individual asset dependency response object.

    Attributes:
        asset_id (AssetDetails | None): The details of the dependent asset.
        access_status (AccessStatus): Enums for access status
        access_reason (ChildAccessReason | None | Unset): The reason this child is accessed by the parent (relationship
            metadata from the dependency record).
    """

    asset_id: AssetDetails | None
    access_status: AccessStatus
    access_reason: ChildAccessReason | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.asset_details import AssetDetails  # noqa: PLC0415

        asset_id: dict[str, Any] | None
        if isinstance(self.asset_id, AssetDetails):
            asset_id = self.asset_id.to_dict()
        else:
            asset_id = self.asset_id

        access_status = self.access_status.value

        access_reason: None | str | Unset
        if isinstance(self.access_reason, Unset):
            access_reason = UNSET
        elif isinstance(self.access_reason, ChildAccessReason):
            access_reason = self.access_reason.value
        else:
            access_reason = self.access_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "assetId": asset_id,
                "accessStatus": access_status,
            }
        )
        if access_reason is not UNSET:
            field_dict["accessReason"] = access_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_details import AssetDetails  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_asset_id(data: object) -> AssetDetails | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                asset_id_type_1 = AssetDetails.from_dict(data)

                return asset_id_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AssetDetails | None, data)

        asset_id = _parse_asset_id(d.pop("assetId"))

        access_status = AccessStatus(d.pop("accessStatus"))

        def _parse_access_reason(data: object) -> ChildAccessReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                access_reason_type_1 = ChildAccessReason(data)

                return access_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChildAccessReason | None | Unset, data)

        access_reason = _parse_access_reason(d.pop("accessReason", UNSET))

        get_asset_dependencies_result = cls(
            asset_id=asset_id,
            access_status=access_status,
            access_reason=access_reason,
        )

        return get_asset_dependencies_result
