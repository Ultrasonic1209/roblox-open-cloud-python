from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.allowlist_type_enum import AllowlistTypeEnum
from ..models.reason_enum import ReasonEnum
from ..models.select_status_enum import SelectStatusEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe_eligibility_reasons_metadata import UniverseEligibilityReasonsMetadata


T = TypeVar("T", bound="UniverseEligibility")


@_attrs_define
class UniverseEligibility:
    """Fields pertaining to universe publish eligibility

    Attributes:
        select_status (SelectStatusEnum): Whether universe is eligible for Select publish audience.
            ref: https://docs.google.com/document/d/1ZyIlRevHZaGIvPdoyzzUf4l3SLrmDGOKBxgnoZU-IzM/edit?usp=sharing
        reasons (list[ReasonEnum]): List of reasons the experience is at-risk of losing Select status, or Applicable and
            not yet eligible.
            Empty when the caller does not have GranularPublish permission for the universe.
        threshold_trigger (int): QPP high-water threshold at which the universe becomes eligible.
        threshold_reset (int): QPP high-water threshold below which an eligible universe is at risk.
        grace_period_days (int): Days a Select-eligible universe can stay below the at-risk QPP reset before losing
            eligibility.
        published_to_gated_audience (bool): True when CAS reports this universe as published under a trusted creator
            tier while it is not select eligible.
        reasons_metadata (UniverseEligibilityReasonsMetadata): Additional metadata keyed by reason name.
            Example: Threshold -> days-at-risk value.
        owner_everyone_tier_without_subscription (bool): True when the owner of this universe passes AMP
            `CoreContentEveryoneTierWithoutSubscription`
            (i.e. would qualify for Everyone tier once the publish fee is covered by a deposit or active subscription).
            Independent of the owner's current tier and active-subscription status.
            Populated for all universe audience types.
        indicator (float | None | Unset): Relative indicator position towards eligibility
        engaged_players_count (int | None | Unset): Raw engaged players count (QPP) from Frost for this universe.
            Null when the caller does not have GranularPublish permission for the universe.
        engaged_players_updated_at (datetime.datetime | None | Unset): Date the engaged players count was last updated
            in Frost.
            Null when unavailable or when the caller does not have GranularPublish permission for the universe.
        under_review (bool | None | Unset): Null when not select-eligible. For select-eligible universes:
            true means still under review; false means safety has passed and catalog is in Roblox Core.
        active_allowlists (list[AllowlistTypeEnum] | None | Unset): Active allowlist types currently applied to this
            universe.
            Omitted from serialization when null or empty.
    """

    select_status: SelectStatusEnum
    reasons: list[ReasonEnum]
    threshold_trigger: int
    threshold_reset: int
    grace_period_days: int
    published_to_gated_audience: bool
    reasons_metadata: UniverseEligibilityReasonsMetadata
    owner_everyone_tier_without_subscription: bool
    indicator: float | None | Unset = UNSET
    engaged_players_count: int | None | Unset = UNSET
    engaged_players_updated_at: datetime.datetime | None | Unset = UNSET
    under_review: bool | None | Unset = UNSET
    active_allowlists: list[AllowlistTypeEnum] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        select_status = self.select_status.value

        reasons = []
        for reasons_item_data in self.reasons:
            reasons_item = reasons_item_data.value
            reasons.append(reasons_item)

        threshold_trigger = self.threshold_trigger

        threshold_reset = self.threshold_reset

        grace_period_days = self.grace_period_days

        published_to_gated_audience = self.published_to_gated_audience

        reasons_metadata = self.reasons_metadata.to_dict()

        owner_everyone_tier_without_subscription = self.owner_everyone_tier_without_subscription

        indicator: float | None | Unset
        if isinstance(self.indicator, Unset):
            indicator = UNSET
        else:
            indicator = self.indicator

        engaged_players_count: int | None | Unset
        if isinstance(self.engaged_players_count, Unset):
            engaged_players_count = UNSET
        else:
            engaged_players_count = self.engaged_players_count

        engaged_players_updated_at: None | str | Unset
        if isinstance(self.engaged_players_updated_at, Unset):
            engaged_players_updated_at = UNSET
        elif isinstance(self.engaged_players_updated_at, datetime.datetime):
            engaged_players_updated_at = self.engaged_players_updated_at.isoformat()
        else:
            engaged_players_updated_at = self.engaged_players_updated_at

        under_review: bool | None | Unset
        if isinstance(self.under_review, Unset):
            under_review = UNSET
        else:
            under_review = self.under_review

        active_allowlists: list[str] | None | Unset
        if isinstance(self.active_allowlists, Unset):
            active_allowlists = UNSET
        elif isinstance(self.active_allowlists, list):
            active_allowlists = []
            for active_allowlists_type_0_item_data in self.active_allowlists:
                active_allowlists_type_0_item = active_allowlists_type_0_item_data.value
                active_allowlists.append(active_allowlists_type_0_item)

        else:
            active_allowlists = self.active_allowlists

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "selectStatus": select_status,
                "reasons": reasons,
                "thresholdTrigger": threshold_trigger,
                "thresholdReset": threshold_reset,
                "gracePeriodDays": grace_period_days,
                "publishedToGatedAudience": published_to_gated_audience,
                "reasonsMetadata": reasons_metadata,
                "ownerEveryoneTierWithoutSubscription": owner_everyone_tier_without_subscription,
            }
        )
        if indicator is not UNSET:
            field_dict["indicator"] = indicator
        if engaged_players_count is not UNSET:
            field_dict["engagedPlayersCount"] = engaged_players_count
        if engaged_players_updated_at is not UNSET:
            field_dict["engagedPlayersUpdatedAt"] = engaged_players_updated_at
        if under_review is not UNSET:
            field_dict["underReview"] = under_review
        if active_allowlists is not UNSET:
            field_dict["activeAllowlists"] = active_allowlists

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.universe_eligibility_reasons_metadata import UniverseEligibilityReasonsMetadata  # noqa: PLC0415

        d = dict(src_dict)
        select_status = SelectStatusEnum(d.pop("selectStatus"))

        reasons = []
        _reasons = d.pop("reasons")
        for reasons_item_data in _reasons:
            reasons_item = ReasonEnum(reasons_item_data)

            reasons.append(reasons_item)

        threshold_trigger = d.pop("thresholdTrigger")

        threshold_reset = d.pop("thresholdReset")

        grace_period_days = d.pop("gracePeriodDays")

        published_to_gated_audience = d.pop("publishedToGatedAudience")

        reasons_metadata = UniverseEligibilityReasonsMetadata.from_dict(d.pop("reasonsMetadata"))

        owner_everyone_tier_without_subscription = d.pop("ownerEveryoneTierWithoutSubscription")

        def _parse_indicator(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        indicator = _parse_indicator(d.pop("indicator", UNSET))

        def _parse_engaged_players_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        engaged_players_count = _parse_engaged_players_count(d.pop("engagedPlayersCount", UNSET))

        def _parse_engaged_players_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                engaged_players_updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return engaged_players_updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        engaged_players_updated_at = _parse_engaged_players_updated_at(d.pop("engagedPlayersUpdatedAt", UNSET))

        def _parse_under_review(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        under_review = _parse_under_review(d.pop("underReview", UNSET))

        def _parse_active_allowlists(data: object) -> list[AllowlistTypeEnum] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                active_allowlists_type_0 = []
                _active_allowlists_type_0 = data
                for active_allowlists_type_0_item_data in _active_allowlists_type_0:
                    active_allowlists_type_0_item = AllowlistTypeEnum(active_allowlists_type_0_item_data)

                    active_allowlists_type_0.append(active_allowlists_type_0_item)

                return active_allowlists_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AllowlistTypeEnum] | None | Unset, data)

        active_allowlists = _parse_active_allowlists(d.pop("activeAllowlists", UNSET))

        universe_eligibility = cls(
            select_status=select_status,
            reasons=reasons,
            threshold_trigger=threshold_trigger,
            threshold_reset=threshold_reset,
            grace_period_days=grace_period_days,
            published_to_gated_audience=published_to_gated_audience,
            reasons_metadata=reasons_metadata,
            owner_everyone_tier_without_subscription=owner_everyone_tier_without_subscription,
            indicator=indicator,
            engaged_players_count=engaged_players_count,
            engaged_players_updated_at=engaged_players_updated_at,
            under_review=under_review,
            active_allowlists=active_allowlists,
        )

        return universe_eligibility
