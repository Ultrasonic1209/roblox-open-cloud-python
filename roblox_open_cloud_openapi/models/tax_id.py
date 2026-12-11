from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.brand_platform_api_tax_id_type import BrandPlatformApiTaxIdType

T = TypeVar("T", bound="TaxId")


@_attrs_define
class TaxId:
    """
    Attributes:
        type_ (BrandPlatformApiTaxIdType):
        id (str):
    """

    type_: BrandPlatformApiTaxIdType
    id: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        id = self.id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = BrandPlatformApiTaxIdType(d.pop("type"))

        id = d.pop("id")

        tax_id = cls(
            type_=type_,
            id=id,
        )

        return tax_id
