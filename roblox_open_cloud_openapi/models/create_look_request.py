from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.validation_type import ValidationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avatar_asset import AvatarAsset
    from ..models.avatar_properties import AvatarProperties
    from ..models.display_properties import DisplayProperties


T = TypeVar("T", bound="CreateLookRequest")


@_attrs_define
class CreateLookRequest:
    """Request model for creating an avatar or makeup look.

    Attributes:
        name (None | str | Unset): Name of a look.
        description (None | str | Unset): Description of a look.
        display_properties (DisplayProperties | None | Unset): Display properties for thumbnail customization
        avatar_properties (AvatarProperties | None | Unset): Avatar properties for thumbnail customization
        assets (list[AvatarAsset] | None | Unset): The assets in the look.
        look_type (None | str | Unset): The look type.
        validation_type (ValidationType | Unset):
        group_id (int | None | Unset): Group the look is for, if any.
    """

    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    display_properties: DisplayProperties | None | Unset = UNSET
    avatar_properties: AvatarProperties | None | Unset = UNSET
    assets: list[AvatarAsset] | None | Unset = UNSET
    look_type: None | str | Unset = UNSET
    validation_type: ValidationType | Unset = UNSET
    group_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.avatar_properties import AvatarProperties  # noqa: PLC0415
        from ..models.display_properties import DisplayProperties  # noqa: PLC0415

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        display_properties: dict[str, Any] | None | Unset
        if isinstance(self.display_properties, Unset):
            display_properties = UNSET
        elif isinstance(self.display_properties, DisplayProperties):
            display_properties = self.display_properties.to_dict()
        else:
            display_properties = self.display_properties

        avatar_properties: dict[str, Any] | None | Unset
        if isinstance(self.avatar_properties, Unset):
            avatar_properties = UNSET
        elif isinstance(self.avatar_properties, AvatarProperties):
            avatar_properties = self.avatar_properties.to_dict()
        else:
            avatar_properties = self.avatar_properties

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
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if display_properties is not UNSET:
            field_dict["displayProperties"] = display_properties
        if avatar_properties is not UNSET:
            field_dict["avatarProperties"] = avatar_properties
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
        from ..models.avatar_properties import AvatarProperties  # noqa: PLC0415
        from ..models.display_properties import DisplayProperties  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_display_properties(data: object) -> DisplayProperties | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                display_properties_type_1 = DisplayProperties.from_dict(data)

                return display_properties_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DisplayProperties | None | Unset, data)

        display_properties = _parse_display_properties(d.pop("displayProperties", UNSET))

        def _parse_avatar_properties(data: object) -> AvatarProperties | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                avatar_properties_type_1 = AvatarProperties.from_dict(data)

                return avatar_properties_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AvatarProperties | None | Unset, data)

        avatar_properties = _parse_avatar_properties(d.pop("avatarProperties", UNSET))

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

        create_look_request = cls(
            name=name,
            description=description,
            display_properties=display_properties,
            avatar_properties=avatar_properties,
            assets=assets,
            look_type=look_type,
            validation_type=validation_type,
            group_id=group_id,
        )

        return create_look_request
