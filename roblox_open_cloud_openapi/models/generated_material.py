from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GeneratedMaterial")


@_attrs_define
class GeneratedMaterial:
    """
    Attributes:
        color_map_url (None | str | Unset):
        normal_map_url (None | str | Unset):
        metalness_map_url (None | str | Unset):
        roughness_map_url (None | str | Unset):
    """

    color_map_url: None | str | Unset = UNSET
    normal_map_url: None | str | Unset = UNSET
    metalness_map_url: None | str | Unset = UNSET
    roughness_map_url: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        color_map_url: None | str | Unset
        if isinstance(self.color_map_url, Unset):
            color_map_url = UNSET
        else:
            color_map_url = self.color_map_url

        normal_map_url: None | str | Unset
        if isinstance(self.normal_map_url, Unset):
            normal_map_url = UNSET
        else:
            normal_map_url = self.normal_map_url

        metalness_map_url: None | str | Unset
        if isinstance(self.metalness_map_url, Unset):
            metalness_map_url = UNSET
        else:
            metalness_map_url = self.metalness_map_url

        roughness_map_url: None | str | Unset
        if isinstance(self.roughness_map_url, Unset):
            roughness_map_url = UNSET
        else:
            roughness_map_url = self.roughness_map_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if color_map_url is not UNSET:
            field_dict["colorMapUrl"] = color_map_url
        if normal_map_url is not UNSET:
            field_dict["normalMapUrl"] = normal_map_url
        if metalness_map_url is not UNSET:
            field_dict["metalnessMapUrl"] = metalness_map_url
        if roughness_map_url is not UNSET:
            field_dict["roughnessMapUrl"] = roughness_map_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_color_map_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color_map_url = _parse_color_map_url(d.pop("colorMapUrl", UNSET))

        def _parse_normal_map_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        normal_map_url = _parse_normal_map_url(d.pop("normalMapUrl", UNSET))

        def _parse_metalness_map_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        metalness_map_url = _parse_metalness_map_url(d.pop("metalnessMapUrl", UNSET))

        def _parse_roughness_map_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        roughness_map_url = _parse_roughness_map_url(d.pop("roughnessMapUrl", UNSET))

        generated_material = cls(
            color_map_url=color_map_url,
            normal_map_url=normal_map_url,
            metalness_map_url=metalness_map_url,
            roughness_map_url=roughness_map_url,
        )

        return generated_material
