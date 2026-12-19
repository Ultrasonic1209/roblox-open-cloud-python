from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v2_beta_1_age_range import V2Beta1AgeRange
    from ..models.v2_beta_1_experience_descriptor import V2Beta1ExperienceDescriptor
    from ..models.v2_beta_1_experience_descriptor_dimension_usage import V2Beta1ExperienceDescriptorDimensionUsage


T = TypeVar("T", bound="V2Beta1ExperienceDescriptorUsage")


@_attrs_define
class V2Beta1ExperienceDescriptorUsage:
    """A content descriptor usage for an experience.

    Attributes:
        name (str | Unset):
        follows_compliance_api_null (bool | Unset):
        follows_compliance_api_value (bool | Unset):
        experience_descriptor (V2Beta1ExperienceDescriptor | Unset): A content descriptor for an experience.
        experience_descriptor_dimension_usages (list[V2Beta1ExperienceDescriptorDimensionUsage] | Unset):
        contains (bool | Unset):
        age_range (V2Beta1AgeRange | Unset): The range of ages this usage applies to (e.g. Usage for paid random item
            for UK would have this age_range set)
        descriptor_display_name (str | Unset):
        age_range_display_name (str | Unset):
    """

    name: str | Unset = UNSET
    follows_compliance_api_null: bool | Unset = UNSET
    follows_compliance_api_value: bool | Unset = UNSET
    experience_descriptor: V2Beta1ExperienceDescriptor | Unset = UNSET
    experience_descriptor_dimension_usages: list[V2Beta1ExperienceDescriptorDimensionUsage] | Unset = UNSET
    contains: bool | Unset = UNSET
    age_range: V2Beta1AgeRange | Unset = UNSET
    descriptor_display_name: str | Unset = UNSET
    age_range_display_name: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        follows_compliance_api_null = self.follows_compliance_api_null

        follows_compliance_api_value = self.follows_compliance_api_value

        experience_descriptor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.experience_descriptor, Unset):
            experience_descriptor = self.experience_descriptor.to_dict()

        experience_descriptor_dimension_usages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.experience_descriptor_dimension_usages, Unset):
            experience_descriptor_dimension_usages = []
            for experience_descriptor_dimension_usages_item_data in self.experience_descriptor_dimension_usages:
                experience_descriptor_dimension_usages_item = experience_descriptor_dimension_usages_item_data.to_dict()
                experience_descriptor_dimension_usages.append(experience_descriptor_dimension_usages_item)

        contains = self.contains

        age_range: dict[str, Any] | Unset = UNSET
        if not isinstance(self.age_range, Unset):
            age_range = self.age_range.to_dict()

        descriptor_display_name = self.descriptor_display_name

        age_range_display_name = self.age_range_display_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if follows_compliance_api_null is not UNSET:
            field_dict["followsComplianceApiNull"] = follows_compliance_api_null
        if follows_compliance_api_value is not UNSET:
            field_dict["followsComplianceApiValue"] = follows_compliance_api_value
        if experience_descriptor is not UNSET:
            field_dict["experienceDescriptor"] = experience_descriptor
        if experience_descriptor_dimension_usages is not UNSET:
            field_dict["experienceDescriptorDimensionUsages"] = experience_descriptor_dimension_usages
        if contains is not UNSET:
            field_dict["contains"] = contains
        if age_range is not UNSET:
            field_dict["ageRange"] = age_range
        if descriptor_display_name is not UNSET:
            field_dict["descriptorDisplayName"] = descriptor_display_name
        if age_range_display_name is not UNSET:
            field_dict["ageRangeDisplayName"] = age_range_display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v2_beta_1_age_range import V2Beta1AgeRange  # noqa: PLC0415
        from ..models.v2_beta_1_experience_descriptor import V2Beta1ExperienceDescriptor  # noqa: PLC0415
        from ..models.v2_beta_1_experience_descriptor_dimension_usage import V2Beta1ExperienceDescriptorDimensionUsage  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        follows_compliance_api_null = d.pop("followsComplianceApiNull", UNSET)

        follows_compliance_api_value = d.pop("followsComplianceApiValue", UNSET)

        _experience_descriptor = d.pop("experienceDescriptor", UNSET)
        experience_descriptor: V2Beta1ExperienceDescriptor | Unset
        if isinstance(_experience_descriptor, Unset):
            experience_descriptor = UNSET
        else:
            experience_descriptor = V2Beta1ExperienceDescriptor.from_dict(_experience_descriptor)

        _experience_descriptor_dimension_usages = d.pop("experienceDescriptorDimensionUsages", UNSET)
        experience_descriptor_dimension_usages: list[V2Beta1ExperienceDescriptorDimensionUsage] | Unset = UNSET
        if _experience_descriptor_dimension_usages is not UNSET:
            experience_descriptor_dimension_usages = []
            for experience_descriptor_dimension_usages_item_data in _experience_descriptor_dimension_usages:
                experience_descriptor_dimension_usages_item = V2Beta1ExperienceDescriptorDimensionUsage.from_dict(
                    experience_descriptor_dimension_usages_item_data
                )

                experience_descriptor_dimension_usages.append(experience_descriptor_dimension_usages_item)

        contains = d.pop("contains", UNSET)

        _age_range = d.pop("ageRange", UNSET)
        age_range: V2Beta1AgeRange | Unset
        if isinstance(_age_range, Unset):
            age_range = UNSET
        else:
            age_range = V2Beta1AgeRange.from_dict(_age_range)

        descriptor_display_name = d.pop("descriptorDisplayName", UNSET)

        age_range_display_name = d.pop("ageRangeDisplayName", UNSET)

        v2_beta_1_experience_descriptor_usage = cls(
            name=name,
            follows_compliance_api_null=follows_compliance_api_null,
            follows_compliance_api_value=follows_compliance_api_value,
            experience_descriptor=experience_descriptor,
            experience_descriptor_dimension_usages=experience_descriptor_dimension_usages,
            contains=contains,
            age_range=age_range,
            descriptor_display_name=descriptor_display_name,
            age_range_display_name=age_range_display_name,
        )

        return v2_beta_1_experience_descriptor_usage
