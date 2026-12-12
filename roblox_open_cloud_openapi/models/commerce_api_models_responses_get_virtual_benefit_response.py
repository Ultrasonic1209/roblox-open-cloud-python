from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.commerce_api_models_responses_get_virtual_benefit_response_status_type import (
    CommerceApiModelsResponsesGetVirtualBenefitResponseStatusType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_commerce_grantable_model import CommerceApiModelsCommerceGrantableModel


T = TypeVar("T", bound="CommerceApiModelsResponsesGetVirtualBenefitResponse")


@_attrs_define
class CommerceApiModelsResponsesGetVirtualBenefitResponse:
    """
    Attributes:
        status (CommerceApiModelsResponsesGetVirtualBenefitResponseStatusType | Unset): The status of the
            GetVirtualBenefit operation.
        commerce_digital_benefit (CommerceApiModelsCommerceGrantableModel | None | Unset): The virtual benefit that was
            retrieved.
    """

    status: CommerceApiModelsResponsesGetVirtualBenefitResponseStatusType | Unset = UNSET
    commerce_digital_benefit: CommerceApiModelsCommerceGrantableModel | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.commerce_api_models_commerce_grantable_model import CommerceApiModelsCommerceGrantableModel  # noqa: PLC0415

        status: int | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        commerce_digital_benefit: dict[str, Any] | None | Unset
        if isinstance(self.commerce_digital_benefit, Unset):
            commerce_digital_benefit = UNSET
        elif isinstance(self.commerce_digital_benefit, CommerceApiModelsCommerceGrantableModel):
            commerce_digital_benefit = self.commerce_digital_benefit.to_dict()
        else:
            commerce_digital_benefit = self.commerce_digital_benefit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if commerce_digital_benefit is not UNSET:
            field_dict["commerceDigitalBenefit"] = commerce_digital_benefit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_commerce_grantable_model import CommerceApiModelsCommerceGrantableModel  # noqa: PLC0415

        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: CommerceApiModelsResponsesGetVirtualBenefitResponseStatusType | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = CommerceApiModelsResponsesGetVirtualBenefitResponseStatusType(_status)

        def _parse_commerce_digital_benefit(data: object) -> CommerceApiModelsCommerceGrantableModel | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                commerce_digital_benefit_type_1 = CommerceApiModelsCommerceGrantableModel.from_dict(data)

                return commerce_digital_benefit_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceApiModelsCommerceGrantableModel | None | Unset, data)

        commerce_digital_benefit = _parse_commerce_digital_benefit(d.pop("commerceDigitalBenefit", UNSET))

        commerce_api_models_responses_get_virtual_benefit_response = cls(
            status=status,
            commerce_digital_benefit=commerce_digital_benefit,
        )

        return commerce_api_models_responses_get_virtual_benefit_response
