from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BodyColorSet")


@_attrs_define
class BodyColorSet:
    """Body colors of the avatar.

    Attributes:
        head_color_3 (None | str | Unset):
        left_arm_color_3 (None | str | Unset):
        left_leg_color_3 (None | str | Unset):
        right_arm_color_3 (None | str | Unset):
        right_leg_color_3 (None | str | Unset):
        torso_color_3 (None | str | Unset):
    """

    head_color_3: None | str | Unset = UNSET
    left_arm_color_3: None | str | Unset = UNSET
    left_leg_color_3: None | str | Unset = UNSET
    right_arm_color_3: None | str | Unset = UNSET
    right_leg_color_3: None | str | Unset = UNSET
    torso_color_3: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        head_color_3: None | str | Unset
        if isinstance(self.head_color_3, Unset):
            head_color_3 = UNSET
        else:
            head_color_3 = self.head_color_3

        left_arm_color_3: None | str | Unset
        if isinstance(self.left_arm_color_3, Unset):
            left_arm_color_3 = UNSET
        else:
            left_arm_color_3 = self.left_arm_color_3

        left_leg_color_3: None | str | Unset
        if isinstance(self.left_leg_color_3, Unset):
            left_leg_color_3 = UNSET
        else:
            left_leg_color_3 = self.left_leg_color_3

        right_arm_color_3: None | str | Unset
        if isinstance(self.right_arm_color_3, Unset):
            right_arm_color_3 = UNSET
        else:
            right_arm_color_3 = self.right_arm_color_3

        right_leg_color_3: None | str | Unset
        if isinstance(self.right_leg_color_3, Unset):
            right_leg_color_3 = UNSET
        else:
            right_leg_color_3 = self.right_leg_color_3

        torso_color_3: None | str | Unset
        if isinstance(self.torso_color_3, Unset):
            torso_color_3 = UNSET
        else:
            torso_color_3 = self.torso_color_3

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if head_color_3 is not UNSET:
            field_dict["headColor3"] = head_color_3
        if left_arm_color_3 is not UNSET:
            field_dict["leftArmColor3"] = left_arm_color_3
        if left_leg_color_3 is not UNSET:
            field_dict["leftLegColor3"] = left_leg_color_3
        if right_arm_color_3 is not UNSET:
            field_dict["rightArmColor3"] = right_arm_color_3
        if right_leg_color_3 is not UNSET:
            field_dict["rightLegColor3"] = right_leg_color_3
        if torso_color_3 is not UNSET:
            field_dict["torsoColor3"] = torso_color_3

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_head_color_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_color_3 = _parse_head_color_3(d.pop("headColor3", UNSET))

        def _parse_left_arm_color_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        left_arm_color_3 = _parse_left_arm_color_3(d.pop("leftArmColor3", UNSET))

        def _parse_left_leg_color_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        left_leg_color_3 = _parse_left_leg_color_3(d.pop("leftLegColor3", UNSET))

        def _parse_right_arm_color_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        right_arm_color_3 = _parse_right_arm_color_3(d.pop("rightArmColor3", UNSET))

        def _parse_right_leg_color_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        right_leg_color_3 = _parse_right_leg_color_3(d.pop("rightLegColor3", UNSET))

        def _parse_torso_color_3(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        torso_color_3 = _parse_torso_color_3(d.pop("torsoColor3", UNSET))

        body_color_set = cls(
            head_color_3=head_color_3,
            left_arm_color_3=left_arm_color_3,
            left_leg_color_3=left_leg_color_3,
            right_arm_color_3=right_arm_color_3,
            right_leg_color_3=right_leg_color_3,
            torso_color_3=torso_color_3,
        )

        return body_color_set
