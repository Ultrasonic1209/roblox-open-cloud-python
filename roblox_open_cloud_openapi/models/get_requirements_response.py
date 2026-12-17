from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.requirements import Requirements

T = TypeVar("T", bound="GetRequirementsResponse")


@_attrs_define
class GetRequirementsResponse:
    """Contains the GetRequirementsResponse details.

    Attributes:
        requirements (list[Requirements]): Outstanding requirements for the user that need to be completed to be
            eligible for monetization in the affiliate program.
    """

    requirements: list[Requirements]

    def to_dict(self) -> dict[str, Any]:
        requirements = []
        for requirements_item_data in self.requirements:
            requirements_item = requirements_item_data.value
            requirements.append(requirements_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "Requirements": requirements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requirements = []
        _requirements = d.pop("Requirements")
        for requirements_item_data in _requirements:
            requirements_item = Requirements(requirements_item_data)

            requirements.append(requirements_item)

        get_requirements_response = cls(
            requirements=requirements,
        )

        return get_requirements_response
