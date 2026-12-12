from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.commerce_common_enums_product_status_type import CommerceCommonEnumsProductStatusType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_external_commerce_product_id import CommerceApiModelsExternalCommerceProductId


T = TypeVar("T", bound="CommerceApiModelsRequestsUpdateCommerceProductStatusRequest")


@_attrs_define
class CommerceApiModelsRequestsUpdateCommerceProductStatusRequest:
    """The request model for the UpdateCommerceProductStatus operation.

    Attributes:
        universe_id (int | Unset): Universe id.
        commerce_product_id (CommerceApiModelsExternalCommerceProductId | None | Unset): Commerce product id.
        new_status (CommerceCommonEnumsProductStatusType | Unset):
    """

    universe_id: int | Unset = UNSET
    commerce_product_id: CommerceApiModelsExternalCommerceProductId | None | Unset = UNSET
    new_status: CommerceCommonEnumsProductStatusType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.commerce_api_models_external_commerce_product_id import CommerceApiModelsExternalCommerceProductId  # noqa: PLC0415

        universe_id = self.universe_id

        commerce_product_id: dict[str, Any] | None | Unset
        if isinstance(self.commerce_product_id, Unset):
            commerce_product_id = UNSET
        elif isinstance(self.commerce_product_id, CommerceApiModelsExternalCommerceProductId):
            commerce_product_id = self.commerce_product_id.to_dict()
        else:
            commerce_product_id = self.commerce_product_id

        new_status: int | Unset = UNSET
        if not isinstance(self.new_status, Unset):
            new_status = self.new_status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if commerce_product_id is not UNSET:
            field_dict["commerceProductId"] = commerce_product_id
        if new_status is not UNSET:
            field_dict["newStatus"] = new_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_external_commerce_product_id import CommerceApiModelsExternalCommerceProductId  # noqa: PLC0415

        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        def _parse_commerce_product_id(data: object) -> CommerceApiModelsExternalCommerceProductId | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                commerce_product_id_type_1 = CommerceApiModelsExternalCommerceProductId.from_dict(data)

                return commerce_product_id_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceApiModelsExternalCommerceProductId | None | Unset, data)

        commerce_product_id = _parse_commerce_product_id(d.pop("commerceProductId", UNSET))

        _new_status = d.pop("newStatus", UNSET)
        new_status: CommerceCommonEnumsProductStatusType | Unset
        if isinstance(_new_status, Unset):
            new_status = UNSET
        else:
            new_status = CommerceCommonEnumsProductStatusType(_new_status)

        commerce_api_models_requests_update_commerce_product_status_request = cls(
            universe_id=universe_id,
            commerce_product_id=commerce_product_id,
            new_status=new_status,
        )

        return commerce_api_models_requests_update_commerce_product_status_request
