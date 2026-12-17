from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_place_safety_status_by_id_response_place_safety_status_type_0 import (
        GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0,
    )


T = TypeVar("T", bound="GetPlaceSafetyStatusByIdResponse")


@_attrs_define
class GetPlaceSafetyStatusByIdResponse:
    """The result of the place safety status API.

    Attributes:
        place_safety_status (GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0 | None | Unset): The safety status
            of the place. This is represented as a dictionary of strings
            and objects to support allowed statuses we want to expose to the public.
    """

    place_safety_status: GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0 | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_place_safety_status_by_id_response_place_safety_status_type_0 import (
            GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0,  # noqa: PLC0415
        )

        place_safety_status: dict[str, Any] | None | Unset
        if isinstance(self.place_safety_status, Unset):
            place_safety_status = UNSET
        elif isinstance(self.place_safety_status, GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0):
            place_safety_status = self.place_safety_status.to_dict()
        else:
            place_safety_status = self.place_safety_status

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if place_safety_status is not UNSET:
            field_dict["placeSafetyStatus"] = place_safety_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_place_safety_status_by_id_response_place_safety_status_type_0 import (
            GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_place_safety_status(
            data: object,
        ) -> GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                place_safety_status_type_0 = GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0.from_dict(data)

                return place_safety_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetPlaceSafetyStatusByIdResponsePlaceSafetyStatusType0 | None | Unset, data)

        place_safety_status = _parse_place_safety_status(d.pop("placeSafetyStatus", UNSET))

        get_place_safety_status_by_id_response = cls(
            place_safety_status=place_safety_status,
        )

        return get_place_safety_status_by_id_response
