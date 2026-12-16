from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_open_cloud_cloud_v2_user_restriction_log_types_moderator import (
        RobloxOpenCloudCloudV2UserRestrictionLogTypesModerator,
    )
    from ..models.roblox_open_cloud_cloud_v2_user_restriction_log_types_restriction_type import (
        RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionType,
    )


T = TypeVar("T", bound="RobloxOpenCloudCloudV2UserRestrictionLog")


@_attrs_define
class RobloxOpenCloudCloudV2UserRestrictionLog:
    """An entity capturing a state change on a type of restriction.

    Attributes:
        user (str | Unset): The user to which this restriction update is applied.
        place (str | Unset): The place in which a user restriction was explicitly updated.
            This field is empty if the log captures a state change applied on the
            universe level.
        moderator (RobloxOpenCloudCloudV2UserRestrictionLogTypesModerator | Unset): An entity capturing the author of a
            state change.
        create_time (datetime.datetime | Unset): When the change happened.
        active (bool | Unset): Whether the restriction was active after the action
            represented by this log.
        start_time (datetime.datetime | Unset): The start time of the restriction.
        duration (str | Unset): The duration of the restriction.

            If not specified, the restriction is permanent.
        private_reason (str | Unset): The reason the restriction was created.

            This field *is not* displayed to the user.
        display_reason (str | Unset): The user-facing reason the restriction was created.

            This field *is* displayed to the user.
        restriction_type (RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionType | Unset): The type of
            restriction.
        exclude_alt_accounts (bool | Unset): When true, the restriction will not be be propagated to alt accounts.

            Defaults to false.
    """

    user: str | Unset = UNSET
    place: str | Unset = UNSET
    moderator: RobloxOpenCloudCloudV2UserRestrictionLogTypesModerator | Unset = UNSET
    create_time: datetime.datetime | Unset = UNSET
    active: bool | Unset = UNSET
    start_time: datetime.datetime | Unset = UNSET
    duration: str | Unset = UNSET
    private_reason: str | Unset = UNSET
    display_reason: str | Unset = UNSET
    restriction_type: RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionType | Unset = UNSET
    exclude_alt_accounts: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user = self.user

        place = self.place

        moderator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.moderator, Unset):
            moderator = self.moderator.to_dict()

        create_time: str | Unset = UNSET
        if not isinstance(self.create_time, Unset):
            create_time = self.create_time.isoformat()

        active = self.active

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        duration = self.duration

        private_reason = self.private_reason

        display_reason = self.display_reason

        restriction_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.restriction_type, Unset):
            restriction_type = self.restriction_type.to_dict()

        exclude_alt_accounts = self.exclude_alt_accounts

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if user is not UNSET:
            field_dict["user"] = user
        if place is not UNSET:
            field_dict["place"] = place
        if moderator is not UNSET:
            field_dict["moderator"] = moderator
        if create_time is not UNSET:
            field_dict["createTime"] = create_time
        if active is not UNSET:
            field_dict["active"] = active
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if duration is not UNSET:
            field_dict["duration"] = duration
        if private_reason is not UNSET:
            field_dict["privateReason"] = private_reason
        if display_reason is not UNSET:
            field_dict["displayReason"] = display_reason
        if restriction_type is not UNSET:
            field_dict["restrictionType"] = restriction_type
        if exclude_alt_accounts is not UNSET:
            field_dict["excludeAltAccounts"] = exclude_alt_accounts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_open_cloud_cloud_v2_user_restriction_log_types_moderator import (
            RobloxOpenCloudCloudV2UserRestrictionLogTypesModerator,  # noqa: PLC0415
        )
        from ..models.roblox_open_cloud_cloud_v2_user_restriction_log_types_restriction_type import (
            RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionType,  # noqa: PLC0415
        )

        d = dict(src_dict)
        user = d.pop("user", UNSET)

        place = d.pop("place", UNSET)

        _moderator = d.pop("moderator", UNSET)
        moderator: RobloxOpenCloudCloudV2UserRestrictionLogTypesModerator | Unset
        if isinstance(_moderator, Unset):
            moderator = UNSET
        else:
            moderator = RobloxOpenCloudCloudV2UserRestrictionLogTypesModerator.from_dict(_moderator)

        _create_time = d.pop("createTime", UNSET)
        create_time: datetime.datetime | Unset
        if isinstance(_create_time, Unset):
            create_time = UNSET
        else:
            create_time = datetime.datetime.fromisoformat(_create_time)

        active = d.pop("active", UNSET)

        _start_time = d.pop("startTime", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time, Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)

        duration = d.pop("duration", UNSET)

        private_reason = d.pop("privateReason", UNSET)

        display_reason = d.pop("displayReason", UNSET)

        _restriction_type = d.pop("restrictionType", UNSET)
        restriction_type: RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionType | Unset
        if isinstance(_restriction_type, Unset):
            restriction_type = UNSET
        else:
            restriction_type = RobloxOpenCloudCloudV2UserRestrictionLogTypesRestrictionType.from_dict(_restriction_type)

        exclude_alt_accounts = d.pop("excludeAltAccounts", UNSET)

        roblox_open_cloud_cloud_v2_user_restriction_log = cls(
            user=user,
            place=place,
            moderator=moderator,
            create_time=create_time,
            active=active,
            start_time=start_time,
            duration=duration,
            private_reason=private_reason,
            display_reason=display_reason,
            restriction_type=restriction_type,
            exclude_alt_accounts=exclude_alt_accounts,
        )

        return roblox_open_cloud_cloud_v2_user_restriction_log
