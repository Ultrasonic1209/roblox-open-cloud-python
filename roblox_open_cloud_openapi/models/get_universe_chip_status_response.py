from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.chip_status_enum import ChipStatusEnum

T = TypeVar("T", bound="GetUniverseChipStatusResponse")


@_attrs_define
class GetUniverseChipStatusResponse:
    """Chip status and presentation metadata for a universe.

    Attributes:
        chip_status (ChipStatusEnum): Summary status displayed for a universe publishing chip.
        icon_name (str): Icon name to display for the chip.
        translated_status (str): Translated status text to display.
        variant (str): Visual variant to apply to the chip.
    """

    chip_status: ChipStatusEnum
    icon_name: str
    translated_status: str
    variant: str

    def to_dict(self) -> dict[str, Any]:
        chip_status = self.chip_status.value

        icon_name = self.icon_name

        translated_status = self.translated_status

        variant = self.variant

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "chipStatus": chip_status,
                "iconName": icon_name,
                "translatedStatus": translated_status,
                "variant": variant,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chip_status = ChipStatusEnum(d.pop("chipStatus"))

        icon_name = d.pop("iconName")

        translated_status = d.pop("translatedStatus")

        variant = d.pop("variant")

        get_universe_chip_status_response = cls(
            chip_status=chip_status,
            icon_name=icon_name,
            translated_status=translated_status,
            variant=variant,
        )

        return get_universe_chip_status_response
