from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.commerce_common_enums_grantable_type import CommerceCommonEnumsGrantableType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CommerceApiModelsRequestsCreateCommerceGrantableRequest")


@_attrs_define
class CommerceApiModelsRequestsCreateCommerceGrantableRequest:
    """Create commerce grantable request associated with a create commerce product request.

    Attributes:
        grantable_type (CommerceCommonEnumsGrantableType | Unset):
        asset_id (None | str | Unset): Asset ID of the grantable.
    """

    grantable_type: CommerceCommonEnumsGrantableType | Unset = UNSET
    asset_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        grantable_type: int | Unset = UNSET
        if not isinstance(self.grantable_type, Unset):
            grantable_type = self.grantable_type.value

        asset_id: None | str | Unset
        if isinstance(self.asset_id, Unset):
            asset_id = UNSET
        else:
            asset_id = self.asset_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if grantable_type is not UNSET:
            field_dict["grantableType"] = grantable_type
        if asset_id is not UNSET:
            field_dict["assetId"] = asset_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _grantable_type = d.pop("grantableType", UNSET)
        grantable_type: CommerceCommonEnumsGrantableType | Unset
        if isinstance(_grantable_type, Unset):
            grantable_type = UNSET
        else:
            grantable_type = CommerceCommonEnumsGrantableType(_grantable_type)

        def _parse_asset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_id = _parse_asset_id(d.pop("assetId", UNSET))

        commerce_api_models_requests_create_commerce_grantable_request = cls(
            grantable_type=grantable_type,
            asset_id=asset_id,
        )

        return commerce_api_models_requests_create_commerce_grantable_request
