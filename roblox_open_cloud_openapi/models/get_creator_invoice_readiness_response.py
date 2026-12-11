from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.creator_invoice_readiness_requirement import CreatorInvoiceReadinessRequirement

T = TypeVar("T", bound="GetCreatorInvoiceReadinessResponse")


@_attrs_define
class GetCreatorInvoiceReadinessResponse:
    """
    Attributes:
        is_ready (bool):
        has_account_info (bool):
        has_invoicing_contact (bool):
        missing_requirements (list[CreatorInvoiceReadinessRequirement]):
    """

    is_ready: bool
    has_account_info: bool
    has_invoicing_contact: bool
    missing_requirements: list[CreatorInvoiceReadinessRequirement]

    def to_dict(self) -> dict[str, Any]:
        is_ready = self.is_ready

        has_account_info = self.has_account_info

        has_invoicing_contact = self.has_invoicing_contact

        missing_requirements = []
        for missing_requirements_item_data in self.missing_requirements:
            missing_requirements_item = missing_requirements_item_data.value
            missing_requirements.append(missing_requirements_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "isReady": is_ready,
                "hasAccountInfo": has_account_info,
                "hasInvoicingContact": has_invoicing_contact,
                "missingRequirements": missing_requirements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        is_ready = d.pop("isReady")

        has_account_info = d.pop("hasAccountInfo")

        has_invoicing_contact = d.pop("hasInvoicingContact")

        missing_requirements = []
        _missing_requirements = d.pop("missingRequirements")
        for missing_requirements_item_data in _missing_requirements:
            missing_requirements_item = CreatorInvoiceReadinessRequirement(missing_requirements_item_data)

            missing_requirements.append(missing_requirements_item)

        get_creator_invoice_readiness_response = cls(
            is_ready=is_ready,
            has_account_info=has_account_info,
            has_invoicing_contact=has_invoicing_contact,
            missing_requirements=missing_requirements,
        )

        return get_creator_invoice_readiness_response
