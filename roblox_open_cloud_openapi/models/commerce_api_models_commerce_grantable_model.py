from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.commerce_common_enums_grantable_type import CommerceCommonEnumsGrantableType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CommerceApiModelsCommerceGrantableModel")


@_attrs_define
class CommerceApiModelsCommerceGrantableModel:
    """Model for a commerce grantable.

    Attributes:
        id (None | str | Unset): Id of the commerce grantable.
        grantable_type (CommerceCommonEnumsGrantableType | Unset):
        grantable_asset_id (None | str | Unset): Asset ID of the grantable.
        developer_product_id (int | None | Unset): Set if the grantable is a developer product. This is the 'new' ID.
        name (None | str | Unset): Name of the grantable.
        description (None | str | Unset): Description of the grantable.
        image_asset_id (int | Unset): Asset ID of a previously uploaded image.
    """

    id: None | str | Unset = UNSET
    grantable_type: CommerceCommonEnumsGrantableType | Unset = UNSET
    grantable_asset_id: None | str | Unset = UNSET
    developer_product_id: int | None | Unset = UNSET
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    image_asset_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        grantable_type: int | Unset = UNSET
        if not isinstance(self.grantable_type, Unset):
            grantable_type = self.grantable_type.value

        grantable_asset_id: None | str | Unset
        if isinstance(self.grantable_asset_id, Unset):
            grantable_asset_id = UNSET
        else:
            grantable_asset_id = self.grantable_asset_id

        developer_product_id: int | None | Unset
        if isinstance(self.developer_product_id, Unset):
            developer_product_id = UNSET
        else:
            developer_product_id = self.developer_product_id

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

        image_asset_id = self.image_asset_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if grantable_type is not UNSET:
            field_dict["grantableType"] = grantable_type
        if grantable_asset_id is not UNSET:
            field_dict["grantableAssetId"] = grantable_asset_id
        if developer_product_id is not UNSET:
            field_dict["developerProductId"] = developer_product_id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if image_asset_id is not UNSET:
            field_dict["imageAssetId"] = image_asset_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        _grantable_type = d.pop("grantableType", UNSET)
        grantable_type: CommerceCommonEnumsGrantableType | Unset
        if isinstance(_grantable_type, Unset):
            grantable_type = UNSET
        else:
            grantable_type = CommerceCommonEnumsGrantableType(_grantable_type)

        def _parse_grantable_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grantable_asset_id = _parse_grantable_asset_id(d.pop("grantableAssetId", UNSET))

        def _parse_developer_product_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        developer_product_id = _parse_developer_product_id(d.pop("developerProductId", UNSET))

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

        image_asset_id = d.pop("imageAssetId", UNSET)

        commerce_api_models_commerce_grantable_model = cls(
            id=id,
            grantable_type=grantable_type,
            grantable_asset_id=grantable_asset_id,
            developer_product_id=developer_product_id,
            name=name,
            description=description,
            image_asset_id=image_asset_id,
        )

        return commerce_api_models_commerce_grantable_model
