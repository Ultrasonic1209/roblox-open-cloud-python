from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreatePlaceOperationRequest")


@_attrs_define
class CreatePlaceOperationRequest:
    """request for Roblox.UniversesApi.CreatePlaceOperationBase

    Attributes:
        template_place_id (int | Unset):
        any_latest_version (bool | Unset): When true, copy the latest saved place content (AssetVersionStatus.Any).
            When false/omitted (default), prefer the latest published version.
    """

    template_place_id: int | Unset = UNSET
    any_latest_version: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        template_place_id = self.template_place_id

        any_latest_version = self.any_latest_version

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if template_place_id is not UNSET:
            field_dict["templatePlaceId"] = template_place_id
        if any_latest_version is not UNSET:
            field_dict["anyLatestVersion"] = any_latest_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        template_place_id = d.pop("templatePlaceId", UNSET)

        any_latest_version = d.pop("anyLatestVersion", UNSET)

        create_place_operation_request = cls(
            template_place_id=template_place_id,
            any_latest_version=any_latest_version,
        )

        return create_place_operation_request
