from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.commerce_common_enums_product_status_type import CommerceCommonEnumsProductStatusType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_requests_create_commerce_grantable_request import (
        CommerceApiModelsRequestsCreateCommerceGrantableRequest,
    )


T = TypeVar("T", bound="CommerceApiModelsRequestsCreateCommerceProductRequest")


@_attrs_define
class CommerceApiModelsRequestsCreateCommerceProductRequest:
    """The request model for the CreateCommerceProduct operation.

    Attributes:
        universe_id (int | Unset): Universe id.
        commerce_item_id (None | str | Unset): Commerce item identifier.
        grantables (list[CommerceApiModelsRequestsCreateCommerceGrantableRequest] | None | Unset): The commerce
            grantables to be bundled to the commerce item.
        initial_status (CommerceCommonEnumsProductStatusType | None | Unset): The status of the commerce product.
    """

    universe_id: int | Unset = UNSET
    commerce_item_id: None | str | Unset = UNSET
    grantables: list[CommerceApiModelsRequestsCreateCommerceGrantableRequest] | None | Unset = UNSET
    initial_status: CommerceCommonEnumsProductStatusType | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        universe_id = self.universe_id

        commerce_item_id: None | str | Unset
        if isinstance(self.commerce_item_id, Unset):
            commerce_item_id = UNSET
        else:
            commerce_item_id = self.commerce_item_id

        grantables: list[dict[str, Any]] | None | Unset
        if isinstance(self.grantables, Unset):
            grantables = UNSET
        elif isinstance(self.grantables, list):
            grantables = []
            for grantables_type_0_item_data in self.grantables:
                grantables_type_0_item = grantables_type_0_item_data.to_dict()
                grantables.append(grantables_type_0_item)

        else:
            grantables = self.grantables

        initial_status: int | None | Unset
        if isinstance(self.initial_status, Unset):
            initial_status = UNSET
        elif isinstance(self.initial_status, CommerceCommonEnumsProductStatusType):
            initial_status = self.initial_status.value
        else:
            initial_status = self.initial_status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if commerce_item_id is not UNSET:
            field_dict["commerceItemId"] = commerce_item_id
        if grantables is not UNSET:
            field_dict["grantables"] = grantables
        if initial_status is not UNSET:
            field_dict["initialStatus"] = initial_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_requests_create_commerce_grantable_request import (
            CommerceApiModelsRequestsCreateCommerceGrantableRequest,  # noqa: PLC0415
        )

        d = dict(src_dict)
        universe_id = d.pop("universeId", UNSET)

        def _parse_commerce_item_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commerce_item_id = _parse_commerce_item_id(d.pop("commerceItemId", UNSET))

        def _parse_grantables(
            data: object,
        ) -> list[CommerceApiModelsRequestsCreateCommerceGrantableRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                grantables_type_0 = []
                _grantables_type_0 = data
                for grantables_type_0_item_data in _grantables_type_0:
                    grantables_type_0_item = CommerceApiModelsRequestsCreateCommerceGrantableRequest.from_dict(
                        grantables_type_0_item_data
                    )

                    grantables_type_0.append(grantables_type_0_item)

                return grantables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CommerceApiModelsRequestsCreateCommerceGrantableRequest] | None | Unset, data)

        grantables = _parse_grantables(d.pop("grantables", UNSET))

        def _parse_initial_status(data: object) -> CommerceCommonEnumsProductStatusType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                initial_status_type_1 = CommerceCommonEnumsProductStatusType(data)

                return initial_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceCommonEnumsProductStatusType | None | Unset, data)

        initial_status = _parse_initial_status(d.pop("initialStatus", UNSET))

        commerce_api_models_requests_create_commerce_product_request = cls(
            universe_id=universe_id,
            commerce_item_id=commerce_item_id,
            grantables=grantables,
            initial_status=initial_status,
        )

        return commerce_api_models_requests_create_commerce_product_request
