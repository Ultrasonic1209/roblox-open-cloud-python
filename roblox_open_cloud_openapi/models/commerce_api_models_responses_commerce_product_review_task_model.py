from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_commerce_shared_v1_product_review_type import RobloxCommerceSharedV1ProductReviewType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CommerceApiModelsResponsesCommerceProductReviewTaskModel")


@_attrs_define
class CommerceApiModelsResponsesCommerceProductReviewTaskModel:
    """Model for a commerce product review task.

    Attributes:
        review_type (RobloxCommerceSharedV1ProductReviewType | Unset):
        review_reference_id (None | str | Unset):
    """

    review_type: RobloxCommerceSharedV1ProductReviewType | Unset = UNSET
    review_reference_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        review_type: int | Unset = UNSET
        if not isinstance(self.review_type, Unset):
            review_type = self.review_type.value

        review_reference_id: None | str | Unset
        if isinstance(self.review_reference_id, Unset):
            review_reference_id = UNSET
        else:
            review_reference_id = self.review_reference_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if review_type is not UNSET:
            field_dict["reviewType"] = review_type
        if review_reference_id is not UNSET:
            field_dict["reviewReferenceId"] = review_reference_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _review_type = d.pop("reviewType", UNSET)
        review_type: RobloxCommerceSharedV1ProductReviewType | Unset
        if isinstance(_review_type, Unset):
            review_type = UNSET
        else:
            review_type = RobloxCommerceSharedV1ProductReviewType(_review_type)

        def _parse_review_reference_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        review_reference_id = _parse_review_reference_id(d.pop("reviewReferenceId", UNSET))

        commerce_api_models_responses_commerce_product_review_task_model = cls(
            review_type=review_type,
            review_reference_id=review_reference_id,
        )

        return commerce_api_models_responses_commerce_product_review_task_model
