from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.struct_fields_type_0 import StructFieldsType0


T = TypeVar("T", bound="Struct")


@_attrs_define
class Struct:
    """
    Attributes:
        fields (None | StructFieldsType0 | Unset):
    """

    fields: None | StructFieldsType0 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.struct_fields_type_0 import StructFieldsType0  # noqa: PLC0415

        fields: dict[str, Any] | None | Unset
        if isinstance(self.fields, Unset):
            fields = UNSET
        elif isinstance(self.fields, StructFieldsType0):
            fields = self.fields.to_dict()
        else:
            fields = self.fields

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.struct_fields_type_0 import StructFieldsType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_fields(data: object) -> None | StructFieldsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                fields_type_0 = StructFieldsType0.from_dict(data)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StructFieldsType0 | Unset, data)

        fields = _parse_fields(d.pop("fields", UNSET))

        struct = cls(
            fields=fields,
        )

        return struct
