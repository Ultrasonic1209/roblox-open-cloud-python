from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.avatar_type import AvatarType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.body_color_set import BodyColorSet
    from ..models.scale import Scale


T = TypeVar("T", bound="AvatarProperties")


@_attrs_define
class AvatarProperties:
    """Avatar properties for thumbnail customization.

    Attributes:
        player_avatar_type (AvatarType | Unset): The avatar's body type, R6 or R15.
        body_color_3_s (BodyColorSet | None | Unset): Body colors of the avatar.
        scale (None | Scale | Unset): Body scale of the avatar.
    """

    player_avatar_type: AvatarType | Unset = UNSET
    body_color_3_s: BodyColorSet | None | Unset = UNSET
    scale: None | Scale | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.body_color_set import BodyColorSet  # noqa: PLC0415
        from ..models.scale import Scale  # noqa: PLC0415

        player_avatar_type: str | Unset = UNSET
        if not isinstance(self.player_avatar_type, Unset):
            player_avatar_type = self.player_avatar_type.value

        body_color_3_s: dict[str, Any] | None | Unset
        if isinstance(self.body_color_3_s, Unset):
            body_color_3_s = UNSET
        elif isinstance(self.body_color_3_s, BodyColorSet):
            body_color_3_s = self.body_color_3_s.to_dict()
        else:
            body_color_3_s = self.body_color_3_s

        scale: dict[str, Any] | None | Unset
        if isinstance(self.scale, Unset):
            scale = UNSET
        elif isinstance(self.scale, Scale):
            scale = self.scale.to_dict()
        else:
            scale = self.scale

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if player_avatar_type is not UNSET:
            field_dict["playerAvatarType"] = player_avatar_type
        if body_color_3_s is not UNSET:
            field_dict["bodyColor3s"] = body_color_3_s
        if scale is not UNSET:
            field_dict["scale"] = scale

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.body_color_set import BodyColorSet  # noqa: PLC0415
        from ..models.scale import Scale  # noqa: PLC0415

        d = dict(src_dict)
        _player_avatar_type = d.pop("playerAvatarType", UNSET)
        player_avatar_type: AvatarType | Unset
        if isinstance(_player_avatar_type, Unset):
            player_avatar_type = UNSET
        else:
            player_avatar_type = AvatarType(_player_avatar_type)

        def _parse_body_color_3_s(data: object) -> BodyColorSet | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                body_color_3_s_type_1 = BodyColorSet.from_dict(data)

                return body_color_3_s_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BodyColorSet | None | Unset, data)

        body_color_3_s = _parse_body_color_3_s(d.pop("bodyColor3s", UNSET))

        def _parse_scale(data: object) -> None | Scale | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scale_type_1 = Scale.from_dict(data)

                return scale_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Scale | Unset, data)

        scale = _parse_scale(d.pop("scale", UNSET))

        avatar_properties = cls(
            player_avatar_type=player_avatar_type,
            body_color_3_s=body_color_3_s,
            scale=scale,
        )

        return avatar_properties
