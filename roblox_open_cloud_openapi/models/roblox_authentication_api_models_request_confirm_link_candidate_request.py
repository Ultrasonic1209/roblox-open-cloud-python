from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_authentication_api_models_request_link_step_up import (
        RobloxAuthenticationApiModelsRequestLinkStepUp,
    )


T = TypeVar("T", bound="RobloxAuthenticationApiModelsRequestConfirmLinkCandidateRequest")


@_attrs_define
class RobloxAuthenticationApiModelsRequestConfirmLinkCandidateRequest:
    """
    Attributes:
        link_candidate_token_id (str | Unset):
        user_id (int | Unset):
        step_up (RobloxAuthenticationApiModelsRequestLinkStepUp | Unset):
        create_new (bool | Unset):
    """

    link_candidate_token_id: str | Unset = UNSET
    user_id: int | Unset = UNSET
    step_up: RobloxAuthenticationApiModelsRequestLinkStepUp | Unset = UNSET
    create_new: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        link_candidate_token_id = self.link_candidate_token_id

        user_id = self.user_id

        step_up: dict[str, Any] | Unset = UNSET
        if not isinstance(self.step_up, Unset):
            step_up = self.step_up.to_dict()

        create_new = self.create_new

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if link_candidate_token_id is not UNSET:
            field_dict["linkCandidateTokenId"] = link_candidate_token_id
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if step_up is not UNSET:
            field_dict["stepUp"] = step_up
        if create_new is not UNSET:
            field_dict["createNew"] = create_new

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_authentication_api_models_request_link_step_up import (
            RobloxAuthenticationApiModelsRequestLinkStepUp,  # noqa: PLC0415
        )

        d = dict(src_dict)
        link_candidate_token_id = d.pop("linkCandidateTokenId", UNSET)

        user_id = d.pop("userId", UNSET)

        _step_up = d.pop("stepUp", UNSET)
        step_up: RobloxAuthenticationApiModelsRequestLinkStepUp | Unset
        if isinstance(_step_up, Unset):
            step_up = UNSET
        else:
            step_up = RobloxAuthenticationApiModelsRequestLinkStepUp.from_dict(_step_up)

        create_new = d.pop("createNew", UNSET)

        roblox_authentication_api_models_request_confirm_link_candidate_request = cls(
            link_candidate_token_id=link_candidate_token_id,
            user_id=user_id,
            step_up=step_up,
            create_new=create_new,
        )

        return roblox_authentication_api_models_request_confirm_link_candidate_request
