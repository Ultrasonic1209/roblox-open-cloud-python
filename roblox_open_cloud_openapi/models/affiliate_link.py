from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.entity_type import EntityType
from ..models.fallback_type import FallbackType
from ..models.referral_code_type import ReferralCodeType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.universe import Universe


T = TypeVar("T", bound="AffiliateLink")


@_attrs_define
class AffiliateLink:
    """Individual Affiliate link object.

    Attributes:
        campaign_name (str): Gets or Sets the CampaignName.
        link_id (str): The generated link Id.
        link_type (str): The link type for the link Id.
        created_utc (datetime.datetime): Date when campaign was created.
        updated_utc (datetime.datetime): Date when campaign was updated.
        referral_code (str): ReferralCode
        referral_code_type (ReferralCodeType): Type of Referral codes
        universe (None | Universe | Unset): Universe Metadata
        launch_data (None | str | Unset): Launch data
        creator_type (EntityType | Unset):
        fallback_type (FallbackType | None | Unset): Fallback type
    """

    campaign_name: str
    link_id: str
    link_type: str
    created_utc: datetime.datetime
    updated_utc: datetime.datetime
    referral_code: str
    referral_code_type: ReferralCodeType
    universe: None | Universe | Unset = UNSET
    launch_data: None | str | Unset = UNSET
    creator_type: EntityType | Unset = UNSET
    fallback_type: FallbackType | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.universe import Universe  # noqa: PLC0415

        campaign_name = self.campaign_name

        link_id = self.link_id

        link_type = self.link_type

        created_utc = self.created_utc.isoformat()

        updated_utc = self.updated_utc.isoformat()

        referral_code = self.referral_code

        referral_code_type = self.referral_code_type.value

        universe: dict[str, Any] | None | Unset
        if isinstance(self.universe, Unset):
            universe = UNSET
        elif isinstance(self.universe, Universe):
            universe = self.universe.to_dict()
        else:
            universe = self.universe

        launch_data: None | str | Unset
        if isinstance(self.launch_data, Unset):
            launch_data = UNSET
        else:
            launch_data = self.launch_data

        creator_type: str | Unset = UNSET
        if not isinstance(self.creator_type, Unset):
            creator_type = self.creator_type.value

        fallback_type: None | str | Unset
        if isinstance(self.fallback_type, Unset):
            fallback_type = UNSET
        elif isinstance(self.fallback_type, FallbackType):
            fallback_type = self.fallback_type.value
        else:
            fallback_type = self.fallback_type

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "campaignName": campaign_name,
                "linkId": link_id,
                "linkType": link_type,
                "createdUtc": created_utc,
                "updatedUtc": updated_utc,
                "referralCode": referral_code,
                "referralCodeType": referral_code_type,
            }
        )
        if universe is not UNSET:
            field_dict["universe"] = universe
        if launch_data is not UNSET:
            field_dict["launchData"] = launch_data
        if creator_type is not UNSET:
            field_dict["creatorType"] = creator_type
        if fallback_type is not UNSET:
            field_dict["fallbackType"] = fallback_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.universe import Universe  # noqa: PLC0415

        d = dict(src_dict)
        campaign_name = d.pop("campaignName")

        link_id = d.pop("linkId")

        link_type = d.pop("linkType")

        created_utc = datetime.datetime.fromisoformat(d.pop("createdUtc"))

        updated_utc = datetime.datetime.fromisoformat(d.pop("updatedUtc"))

        referral_code = d.pop("referralCode")

        referral_code_type = ReferralCodeType(d.pop("referralCodeType"))

        def _parse_universe(data: object) -> None | Universe | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                universe_type_1 = Universe.from_dict(data)

                return universe_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Universe | Unset, data)

        universe = _parse_universe(d.pop("universe", UNSET))

        def _parse_launch_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        launch_data = _parse_launch_data(d.pop("launchData", UNSET))

        _creator_type = d.pop("creatorType", UNSET)
        creator_type: EntityType | Unset
        if isinstance(_creator_type, Unset):
            creator_type = UNSET
        else:
            creator_type = EntityType(_creator_type)

        def _parse_fallback_type(data: object) -> FallbackType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fallback_type_type_1 = FallbackType(data)

                return fallback_type_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FallbackType | None | Unset, data)

        fallback_type = _parse_fallback_type(d.pop("fallbackType", UNSET))

        affiliate_link = cls(
            campaign_name=campaign_name,
            link_id=link_id,
            link_type=link_type,
            created_utc=created_utc,
            updated_utc=updated_utc,
            referral_code=referral_code,
            referral_code_type=referral_code_type,
            universe=universe,
            launch_data=launch_data,
            creator_type=creator_type,
            fallback_type=fallback_type,
        )

        return affiliate_link
