from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.discount_information import DiscountInformation


T = TypeVar("T", bound="TimedOptionForHydration")


@_attrs_define
class TimedOptionForHydration:
    """Timed option for a hydrated avatar item.

    Attributes:
        days (int | Unset):
        price (int | Unset):
        discount_information (DiscountInformation | None | Unset):
    """

    days: int | Unset = UNSET
    price: int | Unset = UNSET
    discount_information: DiscountInformation | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.discount_information import DiscountInformation  # noqa: PLC0415

        days = self.days

        price = self.price

        discount_information: dict[str, Any] | None | Unset
        if isinstance(self.discount_information, Unset):
            discount_information = UNSET
        elif isinstance(self.discount_information, DiscountInformation):
            discount_information = self.discount_information.to_dict()
        else:
            discount_information = self.discount_information

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if days is not UNSET:
            field_dict["days"] = days
        if price is not UNSET:
            field_dict["price"] = price
        if discount_information is not UNSET:
            field_dict["discountInformation"] = discount_information

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discount_information import DiscountInformation  # noqa: PLC0415

        d = dict(src_dict)
        days = d.pop("days", UNSET)

        price = d.pop("price", UNSET)

        def _parse_discount_information(data: object) -> DiscountInformation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                discount_information_type_1 = DiscountInformation.from_dict(data)

                return discount_information_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscountInformation | None | Unset, data)

        discount_information = _parse_discount_information(d.pop("discountInformation", UNSET))

        timed_option_for_hydration = cls(
            days=days,
            price=price,
            discount_information=discount_information,
        )

        return timed_option_for_hydration
