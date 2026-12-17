from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.fallback_type import FallbackType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAffiliateLinkRequest")


@_attrs_define
class CreateAffiliateLinkRequest:
    """Request object in the post body to create Affiliate Link.

    Attributes:
        campaign_name (str): Name of the Campaign.
        universe_id (int | None | Unset): Universe Id.
        launch_data (None | str | Unset): Launch data
        fallback_type (FallbackType | None | Unset): Fallback type
    """

    campaign_name: str
    universe_id: int | None | Unset = UNSET
    launch_data: None | str | Unset = UNSET
    fallback_type: FallbackType | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        campaign_name = self.campaign_name

        universe_id: int | None | Unset
        if isinstance(self.universe_id, Unset):
            universe_id = UNSET
        else:
            universe_id = self.universe_id

        launch_data: None | str | Unset
        if isinstance(self.launch_data, Unset):
            launch_data = UNSET
        else:
            launch_data = self.launch_data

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
            }
        )
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if launch_data is not UNSET:
            field_dict["launchData"] = launch_data
        if fallback_type is not UNSET:
            field_dict["fallbackType"] = fallback_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        campaign_name = d.pop("campaignName")

        def _parse_universe_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        universe_id = _parse_universe_id(d.pop("universeId", UNSET))

        def _parse_launch_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        launch_data = _parse_launch_data(d.pop("launchData", UNSET))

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

        create_affiliate_link_request = cls(
            campaign_name=campaign_name,
            universe_id=universe_id,
            launch_data=launch_data,
            fallback_type=fallback_type,
        )

        return create_affiliate_link_request
