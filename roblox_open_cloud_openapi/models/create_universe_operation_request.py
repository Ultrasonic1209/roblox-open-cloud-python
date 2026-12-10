from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateUniverseOperationRequest")


@_attrs_define
class CreateUniverseOperationRequest:
    """request for Roblox.UniversesApi.CreateUniverseOperation

    Attributes:
        template_place_id (int | Unset):
        is_publish (bool | None | Unset):
    """

    template_place_id: int | Unset = UNSET
    is_publish: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        template_place_id = self.template_place_id

        is_publish: bool | None | Unset
        if isinstance(self.is_publish, Unset):
            is_publish = UNSET
        else:
            is_publish = self.is_publish

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if template_place_id is not UNSET:
            field_dict["templatePlaceId"] = template_place_id
        if is_publish is not UNSET:
            field_dict["isPublish"] = is_publish

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        template_place_id = d.pop("templatePlaceId", UNSET)

        def _parse_is_publish(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_publish = _parse_is_publish(d.pop("isPublish", UNSET))

        create_universe_operation_request = cls(
            template_place_id=template_place_id,
            is_publish=is_publish,
        )

        return create_universe_operation_request
