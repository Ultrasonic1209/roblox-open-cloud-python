from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.asset_sub_type import AssetSubType
from ..models.restriction import Restriction
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishingModel")


@_attrs_define
class PublishingModel:
    """
    Attributes:
        restrictions (list[Restriction] | None | Unset): A list of any publishing restrictions in place
        allowed_sub_types (list[AssetSubType] | None | Unset): A list of allowed asset sub types
        is_allowed (bool | Unset): True if publishing is allowed
    """

    restrictions: list[Restriction] | None | Unset = UNSET
    allowed_sub_types: list[AssetSubType] | None | Unset = UNSET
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

        allowed_sub_types: list[str] | None | Unset
        if isinstance(self.allowed_sub_types, Unset):
            allowed_sub_types = UNSET
        elif isinstance(self.allowed_sub_types, list):
            allowed_sub_types = []
            for allowed_sub_types_type_0_item_data in self.allowed_sub_types:
                allowed_sub_types_type_0_item = allowed_sub_types_type_0_item_data.value
                allowed_sub_types.append(allowed_sub_types_type_0_item)

        else:
            allowed_sub_types = self.allowed_sub_types

        is_allowed = self.is_allowed

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if restrictions is not UNSET:
            field_dict["restrictions"] = restrictions
        if allowed_sub_types is not UNSET:
            field_dict["allowedSubTypes"] = allowed_sub_types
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

        def _parse_allowed_sub_types(data: object) -> list[AssetSubType] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_sub_types_type_0 = []
                _allowed_sub_types_type_0 = data
                for allowed_sub_types_type_0_item_data in _allowed_sub_types_type_0:
                    allowed_sub_types_type_0_item = AssetSubType(allowed_sub_types_type_0_item_data)

                    allowed_sub_types_type_0.append(allowed_sub_types_type_0_item)

                return allowed_sub_types_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AssetSubType] | None | Unset, data)

        allowed_sub_types = _parse_allowed_sub_types(d.pop("allowedSubTypes", UNSET))

        is_allowed = d.pop("isAllowed", UNSET)

        publishing_model = cls(
            restrictions=restrictions,
            allowed_sub_types=allowed_sub_types,
            is_allowed=is_allowed,
        )

        return publishing_model
