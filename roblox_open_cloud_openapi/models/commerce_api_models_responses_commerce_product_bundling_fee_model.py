from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.roblox_commerce_commerce_service_v1_commerce_product_bundling_fee_status import (
    RobloxCommerceCommerceServiceV1CommerceProductBundlingFeeStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_common_models_money import CommerceCommonModelsMoney


T = TypeVar("T", bound="CommerceApiModelsResponsesCommerceProductBundlingFeeModel")


@_attrs_define
class CommerceApiModelsResponsesCommerceProductBundlingFeeModel:
    """Represents a Roblox.Commerce.CommerceService.V1.CommerceProductBundlingFee.

    Attributes:
        bundling_fee_amount (CommerceCommonModelsMoney | None | Unset): The bundling fee for the commerce product.
        note (None | str | Unset): The optional note set by the bundler.
        status (RobloxCommerceCommerceServiceV1CommerceProductBundlingFeeStatus | Unset):
    """

    bundling_fee_amount: CommerceCommonModelsMoney | None | Unset = UNSET
    note: None | str | Unset = UNSET
    status: RobloxCommerceCommerceServiceV1CommerceProductBundlingFeeStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.commerce_common_models_money import CommerceCommonModelsMoney  # noqa: PLC0415

        bundling_fee_amount: dict[str, Any] | None | Unset
        if isinstance(self.bundling_fee_amount, Unset):
            bundling_fee_amount = UNSET
        elif isinstance(self.bundling_fee_amount, CommerceCommonModelsMoney):
            bundling_fee_amount = self.bundling_fee_amount.to_dict()
        else:
            bundling_fee_amount = self.bundling_fee_amount

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        status: int | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if bundling_fee_amount is not UNSET:
            field_dict["bundlingFeeAmount"] = bundling_fee_amount
        if note is not UNSET:
            field_dict["note"] = note
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_common_models_money import CommerceCommonModelsMoney  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_bundling_fee_amount(data: object) -> CommerceCommonModelsMoney | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                bundling_fee_amount_type_1 = CommerceCommonModelsMoney.from_dict(data)

                return bundling_fee_amount_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CommerceCommonModelsMoney | None | Unset, data)

        bundling_fee_amount = _parse_bundling_fee_amount(d.pop("bundlingFeeAmount", UNSET))

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        _status = d.pop("status", UNSET)
        status: RobloxCommerceCommerceServiceV1CommerceProductBundlingFeeStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = RobloxCommerceCommerceServiceV1CommerceProductBundlingFeeStatus(_status)

        commerce_api_models_responses_commerce_product_bundling_fee_model = cls(
            bundling_fee_amount=bundling_fee_amount,
            note=note,
            status=status,
        )

        return commerce_api_models_responses_commerce_product_bundling_fee_model
