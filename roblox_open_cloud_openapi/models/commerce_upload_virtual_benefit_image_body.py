from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, FileTypes, Unset

T = TypeVar("T", bound="CommerceUploadVirtualBenefitImageBody")


@_attrs_define
class CommerceUploadVirtualBenefitImageBody:
    """
    Attributes:
        universe_id (int | Unset): Universe id.
        commerce_product_id_id (int | Unset): The external commerce product id.
        commerce_product_id_external_id (str | Unset): The full external commerce product id.
        image_file (File | Unset): Image file.
    """

    universe_id: int | Unset = UNSET
    commerce_product_id_id: int | Unset = UNSET
    commerce_product_id_external_id: str | Unset = UNSET
    image_file: File | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        commerce_product_id_id = self.commerce_product_id_id

        commerce_product_id_external_id = self.commerce_product_id_external_id

        image_file: FileTypes | Unset = UNSET
        if not isinstance(self.image_file, Unset):
            image_file = self.image_file.to_tuple()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["UniverseId"] = universe_id
        if commerce_product_id_id is not UNSET:
            field_dict["CommerceProductId.Id"] = commerce_product_id_id
        if commerce_product_id_external_id is not UNSET:
            field_dict["CommerceProductId.ExternalId"] = commerce_product_id_external_id
        if image_file is not UNSET:
            field_dict["ImageFile"] = image_file

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.universe_id, Unset):
            files.append(("UniverseId", (None, str(self.universe_id).encode(), "text/plain")))

        if not isinstance(self.commerce_product_id_id, Unset):
            files.append(("CommerceProductId.Id", (None, str(self.commerce_product_id_id).encode(), "text/plain")))

        if not isinstance(self.commerce_product_id_external_id, Unset):
            files.append(
                (
                    "CommerceProductId.ExternalId",
                    (None, str(self.commerce_product_id_external_id).encode(), "text/plain"),
                )
            )

        if not isinstance(self.image_file, Unset):
            files.append(("ImageFile", self.image_file.to_tuple()))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        universe_id = d.pop("UniverseId", UNSET)

        commerce_product_id_id = d.pop("CommerceProductId.Id", UNSET)

        commerce_product_id_external_id = d.pop("CommerceProductId.ExternalId", UNSET)

        _image_file = d.pop("ImageFile", UNSET)
        image_file: File | Unset
        if isinstance(_image_file, Unset):
            image_file = UNSET
        else:
            image_file = File(payload=BytesIO(_image_file))

        commerce_upload_virtual_benefit_image_body = cls(
            universe_id=universe_id,
            commerce_product_id_id=commerce_product_id_id,
            commerce_product_id_external_id=commerce_product_id_external_id,
            image_file=image_file,
        )

        commerce_upload_virtual_benefit_image_body.additional_properties = d
        return commerce_upload_virtual_benefit_image_body

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
