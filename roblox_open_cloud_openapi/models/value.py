from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.kind_oneof_case import KindOneofCase
from ..models.null_value import NullValue
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_value import ListValue
    from ..models.struct import Struct


T = TypeVar("T", bound="Value")


@_attrs_define
class Value:
    """
    Attributes:
        null_value (NullValue | Unset):
        has_null_value (bool | Unset):
        number_value (float | Unset):
        has_number_value (bool | Unset):
        string_value (None | str | Unset):
        has_string_value (bool | Unset):
        bool_value (bool | Unset):
        has_bool_value (bool | Unset):
        struct_value (None | Struct | Unset):
        list_value (ListValue | None | Unset):
        kind_case (KindOneofCase | Unset):
    """

    null_value: NullValue | Unset = UNSET
    has_null_value: bool | Unset = UNSET
    number_value: float | Unset = UNSET
    has_number_value: bool | Unset = UNSET
    string_value: None | str | Unset = UNSET
    has_string_value: bool | Unset = UNSET
    bool_value: bool | Unset = UNSET
    has_bool_value: bool | Unset = UNSET
    struct_value: None | Struct | Unset = UNSET
    list_value: ListValue | None | Unset = UNSET
    kind_case: KindOneofCase | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.list_value import ListValue  # noqa: PLC0415
        from ..models.struct import Struct  # noqa: PLC0415

        null_value: str | Unset = UNSET
        if not isinstance(self.null_value, Unset):
            null_value = self.null_value.value

        has_null_value = self.has_null_value

        number_value = self.number_value

        has_number_value = self.has_number_value

        string_value: None | str | Unset
        if isinstance(self.string_value, Unset):
            string_value = UNSET
        else:
            string_value = self.string_value

        has_string_value = self.has_string_value

        bool_value = self.bool_value

        has_bool_value = self.has_bool_value

        struct_value: dict[str, Any] | None | Unset
        if isinstance(self.struct_value, Unset):
            struct_value = UNSET
        elif isinstance(self.struct_value, Struct):
            struct_value = self.struct_value.to_dict()
        else:
            struct_value = self.struct_value

        list_value: dict[str, Any] | None | Unset
        if isinstance(self.list_value, Unset):
            list_value = UNSET
        elif isinstance(self.list_value, ListValue):
            list_value = self.list_value.to_dict()
        else:
            list_value = self.list_value

        kind_case: str | Unset = UNSET
        if not isinstance(self.kind_case, Unset):
            kind_case = self.kind_case.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if null_value is not UNSET:
            field_dict["nullValue"] = null_value
        if has_null_value is not UNSET:
            field_dict["hasNullValue"] = has_null_value
        if number_value is not UNSET:
            field_dict["numberValue"] = number_value
        if has_number_value is not UNSET:
            field_dict["hasNumberValue"] = has_number_value
        if string_value is not UNSET:
            field_dict["stringValue"] = string_value
        if has_string_value is not UNSET:
            field_dict["hasStringValue"] = has_string_value
        if bool_value is not UNSET:
            field_dict["boolValue"] = bool_value
        if has_bool_value is not UNSET:
            field_dict["hasBoolValue"] = has_bool_value
        if struct_value is not UNSET:
            field_dict["structValue"] = struct_value
        if list_value is not UNSET:
            field_dict["listValue"] = list_value
        if kind_case is not UNSET:
            field_dict["kindCase"] = kind_case

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.list_value import ListValue  # noqa: PLC0415
        from ..models.struct import Struct  # noqa: PLC0415

        d = dict(src_dict)
        _null_value = d.pop("nullValue", UNSET)
        null_value: NullValue | Unset
        if isinstance(_null_value, Unset):
            null_value = UNSET
        else:
            null_value = NullValue(_null_value)

        has_null_value = d.pop("hasNullValue", UNSET)

        number_value = d.pop("numberValue", UNSET)

        has_number_value = d.pop("hasNumberValue", UNSET)

        def _parse_string_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        string_value = _parse_string_value(d.pop("stringValue", UNSET))

        has_string_value = d.pop("hasStringValue", UNSET)

        bool_value = d.pop("boolValue", UNSET)

        has_bool_value = d.pop("hasBoolValue", UNSET)

        def _parse_struct_value(data: object) -> None | Struct | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                struct_value_type_1 = Struct.from_dict(data)

                return struct_value_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Struct | Unset, data)

        struct_value = _parse_struct_value(d.pop("structValue", UNSET))

        def _parse_list_value(data: object) -> ListValue | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                list_value_type_1 = ListValue.from_dict(data)

                return list_value_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ListValue | None | Unset, data)

        list_value = _parse_list_value(d.pop("listValue", UNSET))

        _kind_case = d.pop("kindCase", UNSET)
        kind_case: KindOneofCase | Unset
        if isinstance(_kind_case, Unset):
            kind_case = UNSET
        else:
            kind_case = KindOneofCase(_kind_case)

        value = cls(
            null_value=null_value,
            has_null_value=has_null_value,
            number_value=number_value,
            has_number_value=has_number_value,
            string_value=string_value,
            has_string_value=has_string_value,
            bool_value=bool_value,
            has_bool_value=has_bool_value,
            struct_value=struct_value,
            list_value=list_value,
            kind_case=kind_case,
        )

        return value
