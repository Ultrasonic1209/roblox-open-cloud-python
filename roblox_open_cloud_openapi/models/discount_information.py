from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.discount import Discount


T = TypeVar("T", bound="DiscountInformation")


@_attrs_define
class DiscountInformation:
    """
    Attributes:
        original_price (int | Unset):
        total_amount_saved (int | Unset):
        discounts (list[Discount] | None | Unset):
    """

    original_price: int | Unset = UNSET
    total_amount_saved: int | Unset = UNSET
    discounts: list[Discount] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        original_price = self.original_price

        total_amount_saved = self.total_amount_saved

        discounts: list[dict[str, Any]] | None | Unset
        if isinstance(self.discounts, Unset):
            discounts = UNSET
        elif isinstance(self.discounts, list):
            discounts = []
            for discounts_type_0_item_data in self.discounts:
                discounts_type_0_item = discounts_type_0_item_data.to_dict()
                discounts.append(discounts_type_0_item)

        else:
            discounts = self.discounts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if original_price is not UNSET:
            field_dict["originalPrice"] = original_price
        if total_amount_saved is not UNSET:
            field_dict["totalAmountSaved"] = total_amount_saved
        if discounts is not UNSET:
            field_dict["discounts"] = discounts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discount import Discount  # noqa: PLC0415

        d = dict(src_dict)
        original_price = d.pop("originalPrice", UNSET)

        total_amount_saved = d.pop("totalAmountSaved", UNSET)

        def _parse_discounts(data: object) -> list[Discount] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                discounts_type_0 = []
                _discounts_type_0 = data
                for discounts_type_0_item_data in _discounts_type_0:
                    discounts_type_0_item = Discount.from_dict(discounts_type_0_item_data)

                    discounts_type_0.append(discounts_type_0_item)

                return discounts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Discount] | None | Unset, data)

        discounts = _parse_discounts(d.pop("discounts", UNSET))

        discount_information = cls(
            original_price=original_price,
            total_amount_saved=total_amount_saved,
            discounts=discounts,
        )

        return discount_information
