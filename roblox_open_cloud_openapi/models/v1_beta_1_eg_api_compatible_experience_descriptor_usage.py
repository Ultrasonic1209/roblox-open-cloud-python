from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.v1_beta_1_experience_descriptor import V1Beta1ExperienceDescriptor
    from ..models.v1_beta_1_experience_descriptor_dimension_usage import V1Beta1ExperienceDescriptorDimensionUsage


T = TypeVar("T", bound="V1Beta1EgApiCompatibleExperienceDescriptorUsage")


@_attrs_define
class V1Beta1EgApiCompatibleExperienceDescriptorUsage:
    """FE compatible version of ExperienceDescriptorUsage.

    Attributes:
        name (str | Unset):
        follows_compliance_api (bool | Unset):
        descriptor (V1Beta1ExperienceDescriptor | Unset): A content descriptor for an experience.
        descriptor_dimension_usages (list[V1Beta1ExperienceDescriptorDimensionUsage] | Unset):
        contains (bool | Unset):
    """

    name: str | Unset = UNSET
    follows_compliance_api: bool | Unset = UNSET
    descriptor: V1Beta1ExperienceDescriptor | Unset = UNSET
    descriptor_dimension_usages: list[V1Beta1ExperienceDescriptorDimensionUsage] | Unset = UNSET
    contains: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        follows_compliance_api = self.follows_compliance_api

        descriptor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.descriptor, Unset):
            descriptor = self.descriptor.to_dict()

        descriptor_dimension_usages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.descriptor_dimension_usages, Unset):
            descriptor_dimension_usages = []
            for descriptor_dimension_usages_item_data in self.descriptor_dimension_usages:
                descriptor_dimension_usages_item = descriptor_dimension_usages_item_data.to_dict()
                descriptor_dimension_usages.append(descriptor_dimension_usages_item)

        contains = self.contains

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if follows_compliance_api is not UNSET:
            field_dict["followsComplianceApi"] = follows_compliance_api
        if descriptor is not UNSET:
            field_dict["descriptor"] = descriptor
        if descriptor_dimension_usages is not UNSET:
            field_dict["descriptorDimensionUsages"] = descriptor_dimension_usages
        if contains is not UNSET:
            field_dict["contains"] = contains

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.v1_beta_1_experience_descriptor import V1Beta1ExperienceDescriptor  # noqa: PLC0415
        from ..models.v1_beta_1_experience_descriptor_dimension_usage import V1Beta1ExperienceDescriptorDimensionUsage  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        follows_compliance_api = d.pop("followsComplianceApi", UNSET)

        _descriptor = d.pop("descriptor", UNSET)
        descriptor: V1Beta1ExperienceDescriptor | Unset
        if isinstance(_descriptor, Unset):
            descriptor = UNSET
        else:
            descriptor = V1Beta1ExperienceDescriptor.from_dict(_descriptor)

        _descriptor_dimension_usages = d.pop("descriptorDimensionUsages", UNSET)
        descriptor_dimension_usages: list[V1Beta1ExperienceDescriptorDimensionUsage] | Unset = UNSET
        if _descriptor_dimension_usages is not UNSET:
            descriptor_dimension_usages = []
            for descriptor_dimension_usages_item_data in _descriptor_dimension_usages:
                descriptor_dimension_usages_item = V1Beta1ExperienceDescriptorDimensionUsage.from_dict(
                    descriptor_dimension_usages_item_data
                )

                descriptor_dimension_usages.append(descriptor_dimension_usages_item)

        contains = d.pop("contains", UNSET)

        v1_beta_1_eg_api_compatible_experience_descriptor_usage = cls(
            name=name,
            follows_compliance_api=follows_compliance_api,
            descriptor=descriptor,
            descriptor_dimension_usages=descriptor_dimension_usages,
            contains=contains,
        )

        return v1_beta_1_eg_api_compatible_experience_descriptor_usage
