from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommerceApiModelsResponsesUploadVirtualBenefitImageResponse")


@_attrs_define
class CommerceApiModelsResponsesUploadVirtualBenefitImageResponse:
    """
    Attributes:
        image_asset_id (int | Unset): Image asset id.
    """

    image_asset_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        image_asset_id = self.image_asset_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if image_asset_id is not UNSET:
            field_dict["imageAssetId"] = image_asset_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        image_asset_id = d.pop("imageAssetId", UNSET)

        commerce_api_models_responses_upload_virtual_benefit_image_response = cls(
            image_asset_id=image_asset_id,
        )

        return commerce_api_models_responses_upload_virtual_benefit_image_response
