from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.home_swimlane_ref_type_0 import HomeSwimlaneRefType0


T = TypeVar("T", bound="DefaultGridType0")


@_attrs_define
class DefaultGridType0:
    """Polymorphic bottom-grid descriptor. On the wire it is one of:
    <list type="bullet"><item>`"none"` — no bottom grid</item><item>`{ "swimlane": { ... } }` — swimlane-driven
    grid</item><item>`{ "categoryPath": "..." }` — plain categoryPath search grid</item></list>

        Attributes:
            swimlane (HomeSwimlaneRefType0 | None | Unset): The swimlane used as the bottom slot, when set.
            category_path (None | str | Unset): The categoryPath for a plain search grid (no swimlane).
    """

    swimlane: HomeSwimlaneRefType0 | None | Unset = UNSET
    category_path: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.home_swimlane_ref_type_0 import HomeSwimlaneRefType0  # noqa: PLC0415

        swimlane: dict[str, Any] | None | Unset
        if isinstance(self.swimlane, Unset):
            swimlane = UNSET
        elif isinstance(self.swimlane, HomeSwimlaneRefType0):
            swimlane = self.swimlane.to_dict()
        else:
            swimlane = self.swimlane

        category_path: None | str | Unset
        if isinstance(self.category_path, Unset):
            category_path = UNSET
        else:
            category_path = self.category_path

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if swimlane is not UNSET:
            field_dict["swimlane"] = swimlane
        if category_path is not UNSET:
            field_dict["categoryPath"] = category_path

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.home_swimlane_ref_type_0 import HomeSwimlaneRefType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_swimlane(data: object) -> HomeSwimlaneRefType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_home_swimlane_ref_type_0 = HomeSwimlaneRefType0.from_dict(data)

                return componentsschemas_home_swimlane_ref_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(HomeSwimlaneRefType0 | None | Unset, data)

        swimlane = _parse_swimlane(d.pop("swimlane", UNSET))

        def _parse_category_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_path = _parse_category_path(d.pop("categoryPath", UNSET))

        default_grid_type_0 = cls(
            swimlane=swimlane,
            category_path=category_path,
        )

        return default_grid_type_0
