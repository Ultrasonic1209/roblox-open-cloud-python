from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.restriction import Restriction
from ..types import UNSET, Unset

T = TypeVar("T", bound="SellerOnboardingModel")


@_attrs_define
class SellerOnboardingModel:
    """
    Attributes:
        restrictions (list[Restriction] | None | Unset): A list of any seller onboarding requirements in place
        is_allowed (bool | Unset): True if seller onboarding is allowed
    """

    restrictions: list[Restriction] | None | Unset = UNSET
    is_allowed: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        restrictions: list[str] | None | Unset
        if isinstance(self.restrictions, Unset):
            restrictions = UNSET
        elif isinstance(self.restrictions, list):
            restrictions = []
            for restrictions_type_0_item_data in self.restrictions:
                restrictions_type_0_item = restrictions_type_0_item_data.value
                restrictions.append(restrictions_type_0_item)

        else:
            restrictions = self.restrictions

        is_allowed = self.is_allowed

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if restrictions is not UNSET:
            field_dict["restrictions"] = restrictions
        if is_allowed is not UNSET:
            field_dict["isAllowed"] = is_allowed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_restrictions(data: object) -> list[Restriction] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                restrictions_type_0 = []
                _restrictions_type_0 = data
                for restrictions_type_0_item_data in _restrictions_type_0:
                    restrictions_type_0_item = Restriction(restrictions_type_0_item_data)

                    restrictions_type_0.append(restrictions_type_0_item)

                return restrictions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Restriction] | None | Unset, data)

        restrictions = _parse_restrictions(d.pop("restrictions", UNSET))

        is_allowed = d.pop("isAllowed", UNSET)

        seller_onboarding_model = cls(
            restrictions=restrictions,
            is_allowed=is_allowed,
        )

        return seller_onboarding_model
