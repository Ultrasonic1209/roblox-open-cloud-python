from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.price_experimentation_api_error_code import PriceExperimentationApiErrorCode

T = TypeVar("T", bound="PriceExperimentationApiErrorResponse")


@_attrs_define
class PriceExperimentationApiErrorResponse:
    """This is the base class that all thrown exceptions get transformed into.

    Attributes:
        error_code (PriceExperimentationApiErrorCode): ErrorCodes used in
            PriceExperimentationApi.Models.Responses.ErrorResponse
        error_message (str): The human readable error message.
        field (None | str): The relevant field that caused the error. Should not be translated by the frontend.
    """

    error_code: PriceExperimentationApiErrorCode
    error_message: str
    field: None | str

    def to_dict(self) -> dict[str, Any]:
        error_code = self.error_code.value

        error_message = self.error_message

        field: None | str
        field = self.field

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "errorCode": error_code,
                "errorMessage": error_message,
                "field": field,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        error_code = PriceExperimentationApiErrorCode(d.pop("errorCode"))

        error_message = d.pop("errorMessage")

        def _parse_field(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        field = _parse_field(d.pop("field"))

        price_experimentation_api_error_response = cls(
            error_code=error_code,
            error_message=error_message,
            field=field,
        )

        return price_experimentation_api_error_response
