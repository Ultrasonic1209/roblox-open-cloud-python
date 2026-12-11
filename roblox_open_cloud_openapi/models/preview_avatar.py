from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.look_item_detail_v2 import LookItemDetailV2


T = TypeVar("T", bound="PreviewAvatar")


@_attrs_define
class PreviewAvatar:
    """A look that hasn't been created, as returned by the preview endpoints.

    Attributes:
        total_value (int | Unset): How much the entire look would cost if user did not own a single item within the
            look.
        total_price (int | Unset): Total price in Robux.
            How much the entire look would cost for this particular user who may own certain assets within the look.
        items (list[LookItemDetailV2] | None | Unset): The assets and bundles in this look.
    """

    total_value: int | Unset = UNSET
    total_price: int | Unset = UNSET
    items: list[LookItemDetailV2] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        total_value = self.total_value

        total_price = self.total_price

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)

        else:
            items = self.items

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if total_value is not UNSET:
            field_dict["totalValue"] = total_value
        if total_price is not UNSET:
            field_dict["totalPrice"] = total_price
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.look_item_detail_v2 import LookItemDetailV2  # noqa: PLC0415

        d = dict(src_dict)
        total_value = d.pop("totalValue", UNSET)

        total_price = d.pop("totalPrice", UNSET)

        def _parse_items(data: object) -> list[LookItemDetailV2] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in _items_type_0:
                    items_type_0_item = LookItemDetailV2.from_dict(items_type_0_item_data)

                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LookItemDetailV2] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))

        preview_avatar = cls(
            total_value=total_value,
            total_price=total_price,
            items=items,
        )

        return preview_avatar
