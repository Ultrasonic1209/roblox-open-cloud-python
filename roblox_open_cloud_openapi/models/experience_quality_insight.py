from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.age_guidelines_insight import AgeGuidelinesInsight
    from ..models.default_icon_insight import DefaultIconInsight
    from ..models.default_thumbnail_insight import DefaultThumbnailInsight
    from ..models.root_place_default_name_insight import RootPlaceDefaultNameInsight
    from ..models.root_place_default_or_empty_description_insight import RootPlaceDefaultOrEmptyDescriptionInsight
    from ..models.root_place_similar_to_template_insight import RootPlaceSimilarToTemplateInsight


T = TypeVar("T", bound="ExperienceQualityInsight")


@_attrs_define
class ExperienceQualityInsight:
    """Container for experience quality insight which may have its own metadata.

    Attributes:
        default_icon_insight (DefaultIconInsight | Unset): Insight for default icon.
        default_thumbnail_insight (DefaultThumbnailInsight | Unset): Insight for default thumbnail.
        root_place_default_name_insight (RootPlaceDefaultNameInsight | Unset): Insight for root place default name.
        root_place_default_or_empty_description_insight (RootPlaceDefaultOrEmptyDescriptionInsight | Unset): Insight for
            root place default or empty description.
        age_guidelines_insight (AgeGuidelinesInsight | Unset): Insight for age guidelines.
        root_place_similar_to_template_insight (RootPlaceSimilarToTemplateInsight | Unset): Insight for root place
            similar to template.
    """

    default_icon_insight: DefaultIconInsight | Unset = UNSET
    default_thumbnail_insight: DefaultThumbnailInsight | Unset = UNSET
    root_place_default_name_insight: RootPlaceDefaultNameInsight | Unset = UNSET
    root_place_default_or_empty_description_insight: RootPlaceDefaultOrEmptyDescriptionInsight | Unset = UNSET
    age_guidelines_insight: AgeGuidelinesInsight | Unset = UNSET
    root_place_similar_to_template_insight: RootPlaceSimilarToTemplateInsight | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        default_icon_insight: dict[str, Any] | Unset = UNSET
        if not isinstance(self.default_icon_insight, Unset):
            default_icon_insight = self.default_icon_insight.to_dict()

        default_thumbnail_insight: dict[str, Any] | Unset = UNSET
        if not isinstance(self.default_thumbnail_insight, Unset):
            default_thumbnail_insight = self.default_thumbnail_insight.to_dict()

        root_place_default_name_insight: dict[str, Any] | Unset = UNSET
        if not isinstance(self.root_place_default_name_insight, Unset):
            root_place_default_name_insight = self.root_place_default_name_insight.to_dict()

        root_place_default_or_empty_description_insight: dict[str, Any] | Unset = UNSET
        if not isinstance(self.root_place_default_or_empty_description_insight, Unset):
            root_place_default_or_empty_description_insight = (
                self.root_place_default_or_empty_description_insight.to_dict()
            )

        age_guidelines_insight: dict[str, Any] | Unset = UNSET
        if not isinstance(self.age_guidelines_insight, Unset):
            age_guidelines_insight = self.age_guidelines_insight.to_dict()

        root_place_similar_to_template_insight: dict[str, Any] | Unset = UNSET
        if not isinstance(self.root_place_similar_to_template_insight, Unset):
            root_place_similar_to_template_insight = self.root_place_similar_to_template_insight.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if default_icon_insight is not UNSET:
            field_dict["defaultIconInsight"] = default_icon_insight
        if default_thumbnail_insight is not UNSET:
            field_dict["defaultThumbnailInsight"] = default_thumbnail_insight
        if root_place_default_name_insight is not UNSET:
            field_dict["rootPlaceDefaultNameInsight"] = root_place_default_name_insight
        if root_place_default_or_empty_description_insight is not UNSET:
            field_dict["rootPlaceDefaultOrEmptyDescriptionInsight"] = root_place_default_or_empty_description_insight
        if age_guidelines_insight is not UNSET:
            field_dict["ageGuidelinesInsight"] = age_guidelines_insight
        if root_place_similar_to_template_insight is not UNSET:
            field_dict["rootPlaceSimilarToTemplateInsight"] = root_place_similar_to_template_insight

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.age_guidelines_insight import AgeGuidelinesInsight  # noqa: PLC0415
        from ..models.default_icon_insight import DefaultIconInsight  # noqa: PLC0415
        from ..models.default_thumbnail_insight import DefaultThumbnailInsight  # noqa: PLC0415
        from ..models.root_place_default_name_insight import RootPlaceDefaultNameInsight  # noqa: PLC0415
        from ..models.root_place_default_or_empty_description_insight import RootPlaceDefaultOrEmptyDescriptionInsight  # noqa: PLC0415
        from ..models.root_place_similar_to_template_insight import RootPlaceSimilarToTemplateInsight  # noqa: PLC0415

        d = dict(src_dict)
        _default_icon_insight = d.pop("defaultIconInsight", UNSET)
        default_icon_insight: DefaultIconInsight | Unset
        if isinstance(_default_icon_insight, Unset):
            default_icon_insight = UNSET
        else:
            default_icon_insight = DefaultIconInsight.from_dict(_default_icon_insight)

        _default_thumbnail_insight = d.pop("defaultThumbnailInsight", UNSET)
        default_thumbnail_insight: DefaultThumbnailInsight | Unset
        if isinstance(_default_thumbnail_insight, Unset):
            default_thumbnail_insight = UNSET
        else:
            default_thumbnail_insight = DefaultThumbnailInsight.from_dict(_default_thumbnail_insight)

        _root_place_default_name_insight = d.pop("rootPlaceDefaultNameInsight", UNSET)
        root_place_default_name_insight: RootPlaceDefaultNameInsight | Unset
        if isinstance(_root_place_default_name_insight, Unset):
            root_place_default_name_insight = UNSET
        else:
            root_place_default_name_insight = RootPlaceDefaultNameInsight.from_dict(_root_place_default_name_insight)

        _root_place_default_or_empty_description_insight = d.pop("rootPlaceDefaultOrEmptyDescriptionInsight", UNSET)
        root_place_default_or_empty_description_insight: RootPlaceDefaultOrEmptyDescriptionInsight | Unset
        if isinstance(_root_place_default_or_empty_description_insight, Unset):
            root_place_default_or_empty_description_insight = UNSET
        else:
            root_place_default_or_empty_description_insight = RootPlaceDefaultOrEmptyDescriptionInsight.from_dict(
                _root_place_default_or_empty_description_insight
            )

        _age_guidelines_insight = d.pop("ageGuidelinesInsight", UNSET)
        age_guidelines_insight: AgeGuidelinesInsight | Unset
        if isinstance(_age_guidelines_insight, Unset):
            age_guidelines_insight = UNSET
        else:
            age_guidelines_insight = AgeGuidelinesInsight.from_dict(_age_guidelines_insight)

        _root_place_similar_to_template_insight = d.pop("rootPlaceSimilarToTemplateInsight", UNSET)
        root_place_similar_to_template_insight: RootPlaceSimilarToTemplateInsight | Unset
        if isinstance(_root_place_similar_to_template_insight, Unset):
            root_place_similar_to_template_insight = UNSET
        else:
            root_place_similar_to_template_insight = RootPlaceSimilarToTemplateInsight.from_dict(
                _root_place_similar_to_template_insight
            )

        experience_quality_insight = cls(
            default_icon_insight=default_icon_insight,
            default_thumbnail_insight=default_thumbnail_insight,
            root_place_default_name_insight=root_place_default_name_insight,
            root_place_default_or_empty_description_insight=root_place_default_or_empty_description_insight,
            age_guidelines_insight=age_guidelines_insight,
            root_place_similar_to_template_insight=root_place_similar_to_template_insight,
        )

        return experience_quality_insight
