from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CommerceApiModelsExternalCommerceProductId")


@_attrs_define
class CommerceApiModelsExternalCommerceProductId:
    """Wrapper class for external commerce product id which can optionally include a prefix `COM-`.
    i.e. COM-1234567890 or 1234567890

        Attributes:
            id (int | Unset): The external commerce product id.
            external_id (None | str | Unset): The full external commerce product id.
    """

    id: int | Unset = UNSET
    external_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if external_id is not UNSET:
            field_dict["externalId"] = external_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("externalId", UNSET))

        commerce_api_models_external_commerce_product_id = cls(
            id=id,
            external_id=external_id,
        )

        return commerce_api_models_external_commerce_product_id
