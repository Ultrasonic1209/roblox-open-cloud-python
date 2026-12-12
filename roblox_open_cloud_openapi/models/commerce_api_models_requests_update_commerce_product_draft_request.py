from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_commerce_grantable_model import CommerceApiModelsCommerceGrantableModel
    from ..models.commerce_api_models_external_commerce_product_id import CommerceApiModelsExternalCommerceProductId


T = TypeVar("T", bound="CommerceApiModelsRequestsUpdateCommerceProductDraftRequest")


@_attrs_define
class CommerceApiModelsRequestsUpdateCommerceProductDraftRequest:
    """The request model for the CreateCommerceProduct operation.

    Attributes:
        universe_id (int | Unset): Universe id.
        commerce_product_id (CommerceApiModelsExternalCommerceProductId | None | Unset): Commerce product id.
        grantables (list[CommerceApiModelsCommerceGrantableModel] | None | Unset): The commerce grantables to be bundled
            to the commerce item.
    """

    universe_id: int | Unset = UNSET
    commerce_product_id: CommerceApiModelsExternalCommerceProductId | None | Unset = UNSET
    grantables: list[CommerceApiModelsCommerceGrantableModel] | None | Unset = UNSET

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

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if commerce_product_id is not UNSET:
            field_dict["commerceProductId"] = commerce_product_id
        if grantables is not UNSET:
            field_dict["grantables"] = grantables

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_commerce_grantable_model import CommerceApiModelsCommerceGrantableModel  # noqa: PLC0415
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

        def _parse_grantables(data: object) -> list[CommerceApiModelsCommerceGrantableModel] | None | Unset:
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
                    grantables_type_0_item = CommerceApiModelsCommerceGrantableModel.from_dict(
                        grantables_type_0_item_data
                    )

                    grantables_type_0.append(grantables_type_0_item)

                return grantables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CommerceApiModelsCommerceGrantableModel] | None | Unset, data)

        grantables = _parse_grantables(d.pop("grantables", UNSET))

        commerce_api_models_requests_update_commerce_product_draft_request = cls(
            universe_id=universe_id,
            commerce_product_id=commerce_product_id,
            grantables=grantables,
        )

        return commerce_api_models_requests_update_commerce_product_draft_request
