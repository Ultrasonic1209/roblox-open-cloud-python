from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.packages_api_creator_type import PackagesApiCreatorType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PackageVersionNote")


@_attrs_define
class PackageVersionNote:
    """
    Attributes:
        asset_id (int | Unset):
        asset_version_number (int | Unset):
        version_description (None | str | Unset): The version note description.
        created (datetime.datetime | Unset): The creation time.
        creator_type (PackagesApiCreatorType | Unset):
        creator_target_id (int | Unset): The creator id.
    """

    asset_id: int | Unset = UNSET
    asset_version_number: int | Unset = UNSET
    version_description: None | str | Unset = UNSET
    created: datetime.datetime | Unset = UNSET
    creator_type: PackagesApiCreatorType | Unset = UNSET
    creator_target_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        asset_id = self.asset_id

        asset_version_number = self.asset_version_number

        version_description: None | str | Unset
        if isinstance(self.version_description, Unset):
            version_description = UNSET
        else:
            version_description = self.version_description

        created: str | Unset = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        creator_type: int | Unset = UNSET
        if not isinstance(self.creator_type, Unset):
            creator_type = self.creator_type.value

        creator_target_id = self.creator_target_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id
        if asset_version_number is not UNSET:
            field_dict["assetVersionNumber"] = asset_version_number
        if version_description is not UNSET:
            field_dict["versionDescription"] = version_description
        if created is not UNSET:
            field_dict["created"] = created
        if creator_type is not UNSET:
            field_dict["creatorType"] = creator_type
        if creator_target_id is not UNSET:
            field_dict["creatorTargetId"] = creator_target_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset_id = d.pop("assetId", UNSET)

        asset_version_number = d.pop("assetVersionNumber", UNSET)

        def _parse_version_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        version_description = _parse_version_description(d.pop("versionDescription", UNSET))

        _created = d.pop("created", UNSET)
        created: datetime.datetime | Unset
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = datetime.datetime.fromisoformat(_created)

        _creator_type = d.pop("creatorType", UNSET)
        creator_type: PackagesApiCreatorType | Unset
        if isinstance(_creator_type, Unset):
            creator_type = UNSET
        else:
            creator_type = PackagesApiCreatorType(_creator_type)

        creator_target_id = d.pop("creatorTargetId", UNSET)

        package_version_note = cls(
            asset_id=asset_id,
            asset_version_number=asset_version_number,
            version_description=version_description,
            created=created,
            creator_type=creator_type,
            creator_target_id=creator_target_id,
        )

        return package_version_note
