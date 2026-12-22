from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.category_group_output import CategoryGroupOutput


T = TypeVar("T", bound="GetUniversePresetStateResponse")


@_attrs_define
class GetUniversePresetStateResponse:
    """GetUniversePresetStateResponse returns the current preset chat state for a universe.

    Attributes:
        overall_status (None | str | Unset): DRAFT, PUBLISHING, APPROVED, FAILED_PUBLISH, FAILED_PIPELINE,
            REVOKED_SAFETY, or ROBLOX_DEFAULT.
            FAILED_PUBLISH is a safety rejection on publish. REVOKED_SAFETY is a later rescan taking
            down an already-live set. FAILED_PIPELINE is an internal publish-path failure.
        category_groups (list[CategoryGroupOutput] | None | Unset):
        remaining_publishes (int | Unset): Remaining submissions in the current publish quota window, shared by the
            universe.
            Absent when limiting is disabled, the caller bypasses it, or usage is unavailable.
        has_remaining_publishes (bool | Unset): Gets whether the "remaining_publishes" field is set
        set_level_violation (None | str | Unset): Why a check objected to the set as a whole. Absent when this scan
            found no set-level objection.
            Uses the vocabulary on PresetOutput.violation. A preset whose own violation is PART_OF_SET
            failed as a member of that set; show this reason in its place.
        has_set_level_violation (bool | Unset): Gets whether the "set_level_violation" field is set
    """

    overall_status: None | str | Unset = UNSET
    category_groups: list[CategoryGroupOutput] | None | Unset = UNSET
    remaining_publishes: int | Unset = UNSET
    has_remaining_publishes: bool | Unset = UNSET
    set_level_violation: None | str | Unset = UNSET
    has_set_level_violation: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        overall_status: None | str | Unset
        if isinstance(self.overall_status, Unset):
            overall_status = UNSET
        else:
            overall_status = self.overall_status

        category_groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.category_groups, Unset):
            category_groups = UNSET
        elif isinstance(self.category_groups, list):
            category_groups = []
            for category_groups_type_0_item_data in self.category_groups:
                category_groups_type_0_item = category_groups_type_0_item_data.to_dict()
                category_groups.append(category_groups_type_0_item)

        else:
            category_groups = self.category_groups

        remaining_publishes = self.remaining_publishes

        has_remaining_publishes = self.has_remaining_publishes

        set_level_violation: None | str | Unset
        if isinstance(self.set_level_violation, Unset):
            set_level_violation = UNSET
        else:
            set_level_violation = self.set_level_violation

        has_set_level_violation = self.has_set_level_violation

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if overall_status is not UNSET:
            field_dict["overallStatus"] = overall_status
        if category_groups is not UNSET:
            field_dict["categoryGroups"] = category_groups
        if remaining_publishes is not UNSET:
            field_dict["remainingPublishes"] = remaining_publishes
        if has_remaining_publishes is not UNSET:
            field_dict["hasRemainingPublishes"] = has_remaining_publishes
        if set_level_violation is not UNSET:
            field_dict["setLevelViolation"] = set_level_violation
        if has_set_level_violation is not UNSET:
            field_dict["hasSetLevelViolation"] = has_set_level_violation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.category_group_output import CategoryGroupOutput  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_overall_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        overall_status = _parse_overall_status(d.pop("overallStatus", UNSET))

        def _parse_category_groups(data: object) -> list[CategoryGroupOutput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                category_groups_type_0 = []
                _category_groups_type_0 = data
                for category_groups_type_0_item_data in _category_groups_type_0:
                    category_groups_type_0_item = CategoryGroupOutput.from_dict(category_groups_type_0_item_data)

                    category_groups_type_0.append(category_groups_type_0_item)

                return category_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CategoryGroupOutput] | None | Unset, data)

        category_groups = _parse_category_groups(d.pop("categoryGroups", UNSET))

        remaining_publishes = d.pop("remainingPublishes", UNSET)

        has_remaining_publishes = d.pop("hasRemainingPublishes", UNSET)

        def _parse_set_level_violation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        set_level_violation = _parse_set_level_violation(d.pop("setLevelViolation", UNSET))

        has_set_level_violation = d.pop("hasSetLevelViolation", UNSET)

        get_universe_preset_state_response = cls(
            overall_status=overall_status,
            category_groups=category_groups,
            remaining_publishes=remaining_publishes,
            has_remaining_publishes=has_remaining_publishes,
            set_level_violation=set_level_violation,
            has_set_level_violation=has_set_level_violation,
        )

        return get_universe_preset_state_response
