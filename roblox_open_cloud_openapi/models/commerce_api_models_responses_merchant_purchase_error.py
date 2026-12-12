from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.commerce_api_models_responses_merchant_error_attribute import (
        CommerceApiModelsResponsesMerchantErrorAttribute,
    )


T = TypeVar("T", bound="CommerceApiModelsResponsesMerchantPurchaseError")


@_attrs_define
class CommerceApiModelsResponsesMerchantPurchaseError:
    """Error response for merchant purchase flow.

    Attributes:
        error_message (None | str | Unset): The generic error message returned from merchant API.
        help_link (None | str | Unset): Generic help link for the error returned from merchant API.
        error_attributes (list[CommerceApiModelsResponsesMerchantErrorAttribute] | None | Unset): All available product
            images to display in the product detail page
    """

    error_message: None | str | Unset = UNSET
    help_link: None | str | Unset = UNSET
    error_attributes: list[CommerceApiModelsResponsesMerchantErrorAttribute] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        help_link: None | str | Unset
        if isinstance(self.help_link, Unset):
            help_link = UNSET
        else:
            help_link = self.help_link

        error_attributes: list[dict[str, Any]] | None | Unset
        if isinstance(self.error_attributes, Unset):
            error_attributes = UNSET
        elif isinstance(self.error_attributes, list):
            error_attributes = []
            for error_attributes_type_0_item_data in self.error_attributes:
                error_attributes_type_0_item = error_attributes_type_0_item_data.to_dict()
                error_attributes.append(error_attributes_type_0_item)

        else:
            error_attributes = self.error_attributes

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if help_link is not UNSET:
            field_dict["helpLink"] = help_link
        if error_attributes is not UNSET:
            field_dict["errorAttributes"] = error_attributes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.commerce_api_models_responses_merchant_error_attribute import (
            CommerceApiModelsResponsesMerchantErrorAttribute,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))

        def _parse_help_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        help_link = _parse_help_link(d.pop("helpLink", UNSET))

        def _parse_error_attributes(
            data: object,
        ) -> list[CommerceApiModelsResponsesMerchantErrorAttribute] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                error_attributes_type_0 = []
                _error_attributes_type_0 = data
                for error_attributes_type_0_item_data in _error_attributes_type_0:
                    error_attributes_type_0_item = CommerceApiModelsResponsesMerchantErrorAttribute.from_dict(
                        error_attributes_type_0_item_data
                    )

                    error_attributes_type_0.append(error_attributes_type_0_item)

                return error_attributes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CommerceApiModelsResponsesMerchantErrorAttribute] | None | Unset, data)

        error_attributes = _parse_error_attributes(d.pop("errorAttributes", UNSET))

        commerce_api_models_responses_merchant_purchase_error = cls(
            error_message=error_message,
            help_link=help_link,
            error_attributes=error_attributes,
        )

        return commerce_api_models_responses_merchant_purchase_error
