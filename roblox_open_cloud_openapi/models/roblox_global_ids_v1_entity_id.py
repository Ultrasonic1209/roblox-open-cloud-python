from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_global_entities_v1_entity_id_wildcard import RobloxGlobalEntitiesV1EntityIdWildcard
from ..models.roblox_global_entities_v1_entity_type import RobloxGlobalEntitiesV1EntityType
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGlobalIdsV1EntityId")


@_attrs_define
class RobloxGlobalIdsV1EntityId:
    """
    Attributes:
        type_ (RobloxGlobalEntitiesV1EntityType | Unset):
        string_value (None | str | Unset):
        long_value (int | Unset):
        wildcard_value (RobloxGlobalEntitiesV1EntityIdWildcard | Unset):
        enum_ordinal (int | Unset):
        uuid_value (None | str | Unset):
        value_oneof_case (str | Unset):
    """

    type_: RobloxGlobalEntitiesV1EntityType | Unset = UNSET
    string_value: None | str | Unset = UNSET
    long_value: int | Unset = UNSET
    wildcard_value: RobloxGlobalEntitiesV1EntityIdWildcard | Unset = UNSET
    enum_ordinal: int | Unset = UNSET
    uuid_value: None | str | Unset = UNSET
    value_oneof_case: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        string_value: None | str | Unset
        if isinstance(self.string_value, Unset):
            string_value = UNSET
        else:
            string_value = self.string_value

        long_value = self.long_value

        wildcard_value: str | Unset = UNSET
        if not isinstance(self.wildcard_value, Unset):
            wildcard_value = self.wildcard_value.value

        enum_ordinal = self.enum_ordinal

        uuid_value: None | str | Unset
        if isinstance(self.uuid_value, Unset):
            uuid_value = UNSET
        else:
            uuid_value = self.uuid_value

        value_oneof_case = self.value_oneof_case

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if string_value is not UNSET:
            field_dict["stringValue"] = string_value
        if long_value is not UNSET:
            field_dict["longValue"] = long_value
        if wildcard_value is not UNSET:
            field_dict["wildcardValue"] = wildcard_value
        if enum_ordinal is not UNSET:
            field_dict["enumOrdinal"] = enum_ordinal
        if uuid_value is not UNSET:
            field_dict["uuidValue"] = uuid_value
        if value_oneof_case is not UNSET:
            field_dict["valueOneofCase"] = value_oneof_case

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: RobloxGlobalEntitiesV1EntityType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = RobloxGlobalEntitiesV1EntityType(_type_)

        def _parse_string_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        string_value = _parse_string_value(d.pop("stringValue", UNSET))

        long_value = d.pop("longValue", UNSET)

        _wildcard_value = d.pop("wildcardValue", UNSET)
        wildcard_value: RobloxGlobalEntitiesV1EntityIdWildcard | Unset
        if isinstance(_wildcard_value, Unset):
            wildcard_value = UNSET
        else:
            wildcard_value = RobloxGlobalEntitiesV1EntityIdWildcard(_wildcard_value)

        enum_ordinal = d.pop("enumOrdinal", UNSET)

        def _parse_uuid_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uuid_value = _parse_uuid_value(d.pop("uuidValue", UNSET))

        value_oneof_case = d.pop("valueOneofCase", UNSET)

        roblox_global_ids_v1_entity_id = cls(
            type_=type_,
            string_value=string_value,
            long_value=long_value,
            wildcard_value=wildcard_value,
            enum_ordinal=enum_ordinal,
            uuid_value=uuid_value,
            value_oneof_case=value_oneof_case,
        )

        return roblox_global_ids_v1_entity_id
