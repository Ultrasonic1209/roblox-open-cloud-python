from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.validation_type import ValidationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avatar_asset import AvatarAsset


T = TypeVar("T", bound="PreviewLookRequest")


@_attrs_define
class PreviewLookRequest:
    """Request model for preview avatar endpoint

    Attributes:
        assets (list[AvatarAsset] | None | Unset): The assets in the look.
        look_type (None | str | Unset): The look type.
        validation_type (ValidationType | Unset):
        group_id (int | None | Unset): Group the look is for, if any.
    """

    assets: list[AvatarAsset] | None | Unset = UNSET
    look_type: None | str | Unset = UNSET
    validation_type: ValidationType | Unset = UNSET
    group_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        assets: list[dict[str, Any]] | None | Unset
        if isinstance(self.assets, Unset):
            assets = UNSET
        elif isinstance(self.assets, list):
            assets = []
            for assets_type_0_item_data in self.assets:
                assets_type_0_item = assets_type_0_item_data.to_dict()
                assets.append(assets_type_0_item)

        else:
            assets = self.assets

        look_type: None | str | Unset
        if isinstance(self.look_type, Unset):
            look_type = UNSET
        else:
            look_type = self.look_type

        validation_type: str | Unset = UNSET
        if not isinstance(self.validation_type, Unset):
            validation_type = self.validation_type.value

        group_id: int | None | Unset
        if isinstance(self.group_id, Unset):
            group_id = UNSET
        else:
            group_id = self.group_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if assets is not UNSET:
            field_dict["assets"] = assets
        if look_type is not UNSET:
            field_dict["lookType"] = look_type
        if validation_type is not UNSET:
            field_dict["validationType"] = validation_type
        if group_id is not UNSET:
            field_dict["groupId"] = group_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avatar_asset import AvatarAsset  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_assets(data: object) -> list[AvatarAsset] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assets_type_0 = []
                _assets_type_0 = data
                for assets_type_0_item_data in _assets_type_0:
                    assets_type_0_item = AvatarAsset.from_dict(assets_type_0_item_data)

                    assets_type_0.append(assets_type_0_item)

                return assets_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AvatarAsset] | None | Unset, data)

        assets = _parse_assets(d.pop("assets", UNSET))

        def _parse_look_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        look_type = _parse_look_type(d.pop("lookType", UNSET))

        _validation_type = d.pop("validationType", UNSET)
        validation_type: ValidationType | Unset
        if isinstance(_validation_type, Unset):
            validation_type = UNSET
        else:
            validation_type = ValidationType(_validation_type)

        def _parse_group_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        group_id = _parse_group_id(d.pop("groupId", UNSET))

        preview_look_request = cls(
            assets=assets,
            look_type=look_type,
            validation_type=validation_type,
            group_id=group_id,
        )

        return preview_look_request
