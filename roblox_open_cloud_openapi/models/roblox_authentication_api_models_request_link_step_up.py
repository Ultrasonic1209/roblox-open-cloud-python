from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxAuthenticationApiModelsRequestLinkStepUp")


@_attrs_define
class RobloxAuthenticationApiModelsRequestLinkStepUp:
    """
    Attributes:
        type_ (str | Unset):
        session_token (str | Unset):
        code (str | Unset):
    """

    type_: str | Unset = UNSET
    session_token: str | Unset = UNSET
    code: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        session_token = self.session_token

        code = self.code

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if session_token is not UNSET:
            field_dict["sessionToken"] = session_token
        if code is not UNSET:
            field_dict["code"] = code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type", UNSET)

        session_token = d.pop("sessionToken", UNSET)

        code = d.pop("code", UNSET)

        roblox_authentication_api_models_request_link_step_up = cls(
            type_=type_,
            session_token=session_token,
            code=code,
        )

        return roblox_authentication_api_models_request_link_step_up
