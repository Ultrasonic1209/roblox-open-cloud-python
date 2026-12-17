from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.fallback_type import FallbackType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.experience_join_data import ExperienceJoinData


T = TypeVar("T", bound="ResolveAffiliateLinkByReferralCodeResponse")


@_attrs_define
class ResolveAffiliateLinkByReferralCodeResponse:
    """Response for ResolveAffiliateLinkByReferralCode

    Attributes:
        link_id (str): Link Id to redirect to.
        link_type (str): The link type for the link Id.
        universe_id (int | None | Unset): Universe Id
        experience_join_data (ExperienceJoinData | None | Unset): Join data : this should get deprecated after the
            migration.
        join_data (ExperienceJoinData | None | Unset): Join data
        fallback_type (FallbackType | None | Unset): Fallback type
        fallback_id (int | None | Unset): Fallback Id
    """

    link_id: str
    link_type: str
    universe_id: int | None | Unset = UNSET
    experience_join_data: ExperienceJoinData | None | Unset = UNSET
    join_data: ExperienceJoinData | None | Unset = UNSET
    fallback_type: FallbackType | None | Unset = UNSET
    fallback_id: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.experience_join_data import ExperienceJoinData  # noqa: PLC0415

        link_id = self.link_id

        link_type = self.link_type

        universe_id: int | None | Unset
        if isinstance(self.universe_id, Unset):
            universe_id = UNSET
        else:
            universe_id = self.universe_id

        experience_join_data: dict[str, Any] | None | Unset
        if isinstance(self.experience_join_data, Unset):
            experience_join_data = UNSET
        elif isinstance(self.experience_join_data, ExperienceJoinData):
            experience_join_data = self.experience_join_data.to_dict()
        else:
            experience_join_data = self.experience_join_data

        join_data: dict[str, Any] | None | Unset
        if isinstance(self.join_data, Unset):
            join_data = UNSET
        elif isinstance(self.join_data, ExperienceJoinData):
            join_data = self.join_data.to_dict()
        else:
            join_data = self.join_data

        fallback_type: None | str | Unset
        if isinstance(self.fallback_type, Unset):
            fallback_type = UNSET
        elif isinstance(self.fallback_type, FallbackType):
            fallback_type = self.fallback_type.value
        else:
            fallback_type = self.fallback_type

        fallback_id: int | None | Unset
        if isinstance(self.fallback_id, Unset):
            fallback_id = UNSET
        else:
            fallback_id = self.fallback_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "linkId": link_id,
                "linkType": link_type,
            }
        )
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if experience_join_data is not UNSET:
            field_dict["experienceJoinData"] = experience_join_data
        if join_data is not UNSET:
            field_dict["joinData"] = join_data
        if fallback_type is not UNSET:
            field_dict["fallbackType"] = fallback_type
        if fallback_id is not UNSET:
            field_dict["fallbackId"] = fallback_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.experience_join_data import ExperienceJoinData  # noqa: PLC0415

        d = dict(src_dict)
        link_id = d.pop("linkId")

        link_type = d.pop("linkType")

        def _parse_universe_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        universe_id = _parse_universe_id(d.pop("universeId", UNSET))

        def _parse_experience_join_data(data: object) -> ExperienceJoinData | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                experience_join_data_type_1 = ExperienceJoinData.from_dict(data)

                return experience_join_data_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExperienceJoinData | None | Unset, data)

        experience_join_data = _parse_experience_join_data(d.pop("experienceJoinData", UNSET))

        def _parse_join_data(data: object) -> ExperienceJoinData | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                join_data_type_1 = ExperienceJoinData.from_dict(data)

                return join_data_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExperienceJoinData | None | Unset, data)

        join_data = _parse_join_data(d.pop("joinData", UNSET))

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

        def _parse_fallback_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        fallback_id = _parse_fallback_id(d.pop("fallbackId", UNSET))

        resolve_affiliate_link_by_referral_code_response = cls(
            link_id=link_id,
            link_type=link_type,
            universe_id=universe_id,
            experience_join_data=experience_join_data,
            join_data=join_data,
            fallback_type=fallback_type,
            fallback_id=fallback_id,
        )

        return resolve_affiliate_link_by_referral_code_response
