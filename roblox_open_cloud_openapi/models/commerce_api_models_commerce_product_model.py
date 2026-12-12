from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_commerce_grantable_model import CommerceApiModelsCommerceGrantableModel
    from ..models.commerce_api_models_commerce_item_model import CommerceApiModelsCommerceItemModel
    from ..models.commerce_api_models_responses_commerce_product_bundling_fee_model import (
        CommerceApiModelsResponsesCommerceProductBundlingFeeModel,
    )
    from ..models.commerce_api_models_responses_commerce_product_review_task_model import (
        CommerceApiModelsResponsesCommerceProductReviewTaskModel,
    )


T = TypeVar("T", bound="CommerceApiModelsCommerceProductModel")


@_attrs_define
class CommerceApiModelsCommerceProductModel:
    """Model for a commerce product.

    Attributes:
        id (None | str | Unset): Id of the commerce product.
        commerce_item (CommerceApiModelsCommerceItemModel | None | Unset): The commerce item associated with the
            commerce product.
        commerce_grantables (list[CommerceApiModelsCommerceGrantableModel] | None | Unset): The commerce grantables
            associated with the commerce product.
        bundling_fee (CommerceApiModelsResponsesCommerceProductBundlingFeeModel | None | Unset): The commerce product's
            bundling fee.
        review_tasks (list[CommerceApiModelsResponsesCommerceProductReviewTaskModel] | None | Unset): The violation
            associated with a moderated commerce product.
    """

    id: None | str | Unset = UNSET
    commerce_item: CommerceApiModelsCommerceItemModel | None | Unset = UNSET
    commerce_grantables: list[CommerceApiModelsCommerceGrantableModel] | None | Unset = UNSET
    bundling_fee: CommerceApiModelsResponsesCommerceProductBundlingFeeModel | None | Unset = UNSET
    review_tasks: list[CommerceApiModelsResponsesCommerceProductReviewTaskModel] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.commerce_api_models_commerce_item_model import CommerceApiModelsCommerceItemModel  # noqa: PLC0415
        from ..models.commerce_api_models_responses_commerce_product_bundling_fee_model import (
            CommerceApiModelsResponsesCommerceProductBundlingFeeModel,  # noqa: PLC0415
        )

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        commerce_item: dict[str, Any] | None | Unset
        if isinstance(self.commerce_item, Unset):
            commerce_item = UNSET
        elif isinstance(self.commerce_item, CommerceApiModelsCommerceItemModel):
            commerce_item = self.commerce_item.to_dict()
        else:
            commerce_item = self.commerce_item

        commerce_grantables: list[dict[str, Any]] | None | Unset
        if isinstance(self.commerce_grantables, Unset):
            commerce_grantables = UNSET
        elif isinstance(self.commerce_grantables, list):
            commerce_grantables = []
            for commerce_grantables_type_0_item_data in self.commerce_grantables:
                commerce_grantables_type_0_item = commerce_grantables_type_0_item_data.to_dict()
                commerce_grantables.append(commerce_grantables_type_0_item)

        else:
            commerce_grantables = self.commerce_grantables

        bundling_fee: dict[str, Any] | None | Unset
        if isinstance(self.bundling_fee, Unset):
            bundling_fee = UNSET
        elif isinstance(self.bundling_fee, CommerceApiModelsResponsesCommerceProductBundlingFeeModel):
            bundling_fee = self.bundling_fee.to_dict()
        else:
            bundling_fee = self.bundling_fee

        review_tasks: list[dict[str, Any]] | None | Unset
        if isinstance(self.review_tasks, Unset):
            review_tasks = UNSET
        elif isinstance(self.review_tasks, list):
            review_tasks = []
            for review_tasks_type_0_item_data in self.review_tasks:
                review_tasks_type_0_item = review_tasks_type_0_item_data.to_dict()
                review_tasks.append(review_tasks_type_0_item)

        else:
            review_tasks = self.review_tasks

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if commerce_item is not UNSET:
            field_dict["commerceItem"] = commerce_item
        if commerce_grantables is not UNSET:
            field_dict["commerceGrantables"] = commerce_grantables
        if bundling_fee is not UNSET:
            field_dict["bundlingFee"] = bundling_fee
        if review_tasks is not UNSET:
            field_dict["reviewTasks"] = review_tasks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_commerce_grantable_model import CommerceApiModelsCommerceGrantableModel  # noqa: PLC0415
        from ..models.commerce_api_models_commerce_item_model import CommerceApiModelsCommerceItemModel  # noqa: PLC0415
        from ..models.commerce_api_models_responses_commerce_product_bundling_fee_model import (
            CommerceApiModelsResponsesCommerceProductBundlingFeeModel,  # noqa: PLC0415
        )
        from ..models.commerce_api_models_responses_commerce_product_review_task_model import (
            CommerceApiModelsResponsesCommerceProductReviewTaskModel,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        def _parse_commerce_item(data: object) -> CommerceApiModelsCommerceItemModel | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                commerce_item_type_1 = CommerceApiModelsCommerceItemModel.from_dict(data)

                return commerce_item_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceApiModelsCommerceItemModel | None | Unset, data)

        commerce_item = _parse_commerce_item(d.pop("commerceItem", UNSET))

        def _parse_commerce_grantables(data: object) -> list[CommerceApiModelsCommerceGrantableModel] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                commerce_grantables_type_0 = []
                _commerce_grantables_type_0 = data
                for commerce_grantables_type_0_item_data in _commerce_grantables_type_0:
                    commerce_grantables_type_0_item = CommerceApiModelsCommerceGrantableModel.from_dict(
                        commerce_grantables_type_0_item_data
                    )

                    commerce_grantables_type_0.append(commerce_grantables_type_0_item)

                return commerce_grantables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CommerceApiModelsCommerceGrantableModel] | None | Unset, data)

        commerce_grantables = _parse_commerce_grantables(d.pop("commerceGrantables", UNSET))

        def _parse_bundling_fee(
            data: object,
        ) -> CommerceApiModelsResponsesCommerceProductBundlingFeeModel | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                bundling_fee_type_1 = CommerceApiModelsResponsesCommerceProductBundlingFeeModel.from_dict(data)

                return bundling_fee_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceApiModelsResponsesCommerceProductBundlingFeeModel | None | Unset, data)

        bundling_fee = _parse_bundling_fee(d.pop("bundlingFee", UNSET))

        def _parse_review_tasks(
            data: object,
        ) -> list[CommerceApiModelsResponsesCommerceProductReviewTaskModel] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                review_tasks_type_0 = []
                _review_tasks_type_0 = data
                for review_tasks_type_0_item_data in _review_tasks_type_0:
                    review_tasks_type_0_item = CommerceApiModelsResponsesCommerceProductReviewTaskModel.from_dict(
                        review_tasks_type_0_item_data
                    )

                    review_tasks_type_0.append(review_tasks_type_0_item)

                return review_tasks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CommerceApiModelsResponsesCommerceProductReviewTaskModel] | None | Unset, data)

        review_tasks = _parse_review_tasks(d.pop("reviewTasks", UNSET))

        commerce_api_models_commerce_product_model = cls(
            id=id,
            commerce_item=commerce_item,
            commerce_grantables=commerce_grantables,
            bundling_fee=bundling_fee,
            review_tasks=review_tasks,
        )

        return commerce_api_models_commerce_product_model
