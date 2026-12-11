from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Scale")


@_attrs_define
class Scale:
    """Body scale of the avatar.

    Attributes:
        height (float | Unset):
        width (float | Unset):
        head (float | None | Unset):
        proportion (float | None | Unset):
        body_type (float | None | Unset):
        depth (float | Unset):
    """

    height: float | Unset = UNSET
    width: float | Unset = UNSET
    head: float | None | Unset = UNSET
    proportion: float | None | Unset = UNSET
    body_type: float | None | Unset = UNSET
    depth: float | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        height = self.height

        width = self.width

        head: float | None | Unset
        if isinstance(self.head, Unset):
            head = UNSET
        else:
            head = self.head

        proportion: float | None | Unset
        if isinstance(self.proportion, Unset):
            proportion = UNSET
        else:
            proportion = self.proportion

        body_type: float | None | Unset
        if isinstance(self.body_type, Unset):
            body_type = UNSET
        else:
            body_type = self.body_type

        depth = self.depth

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if height is not UNSET:
            field_dict["height"] = height
        if width is not UNSET:
            field_dict["width"] = width
        if head is not UNSET:
            field_dict["head"] = head
        if proportion is not UNSET:
            field_dict["proportion"] = proportion
        if body_type is not UNSET:
            field_dict["bodyType"] = body_type
        if depth is not UNSET:
            field_dict["depth"] = depth

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        height = d.pop("height", UNSET)

        width = d.pop("width", UNSET)

        def _parse_head(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        head = _parse_head(d.pop("head", UNSET))

        def _parse_proportion(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        proportion = _parse_proportion(d.pop("proportion", UNSET))

        def _parse_body_type(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        body_type = _parse_body_type(d.pop("bodyType", UNSET))

        depth = d.pop("depth", UNSET)

        scale = cls(
            height=height,
            width=width,
            head=head,
            proportion=proportion,
            body_type=body_type,
            depth=depth,
        )

        return scale
