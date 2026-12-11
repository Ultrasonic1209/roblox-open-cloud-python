from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.tax_id import TaxId


T = TypeVar("T", bound="CreatorAccountInfo")


@_attrs_define
class CreatorAccountInfo:
    """
    Attributes:
        entity_name (str):
        tax_id (TaxId):
    """

    entity_name: str
    tax_id: TaxId

    def to_dict(self) -> dict[str, Any]:
        entity_name = self.entity_name

        tax_id = self.tax_id.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "entityName": entity_name,
                "taxId": tax_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tax_id import TaxId  # noqa: PLC0415

        d = dict(src_dict)
        entity_name = d.pop("entityName")

        tax_id = TaxId.from_dict(d.pop("taxId"))

        creator_account_info = cls(
            entity_name=entity_name,
            tax_id=tax_id,
        )

        return creator_account_info
