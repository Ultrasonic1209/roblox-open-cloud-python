from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.shops_api_product_type import ShopsApiProductType

T = TypeVar("T", bound="ItemIdentifier")


@_attrs_define
class ItemIdentifier:
    """Identifies an item by its type and ID.

    Attributes:
        type_ (ShopsApiProductType): The type of a shop item. See https://github.rbx.com/Roblox/service-
            contracts/blob/master/protos/roblox/virtualeconomy/virtualeconomyproducts/shared/v1/product_type.proto
        id (str): Item identifier.
    """

    type_: ShopsApiProductType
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
        type_ = ShopsApiProductType(d.pop("type"))

        id = d.pop("id")

        item_identifier = cls(
            type_=type_,
            id=id,
        )

        return item_identifier
