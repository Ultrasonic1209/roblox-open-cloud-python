from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_authentication_api_models_request_external_access_request_identity_provider_platform_type import (
    RobloxAuthenticationApiModelsRequestExternalAccessRequestIdentityProviderPlatformType,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.roblox_authentication_api_models_request_external_access_request_additional_info_payload import (
        RobloxAuthenticationApiModelsRequestExternalAccessRequestAdditionalInfoPayload,
    )


T = TypeVar("T", bound="RobloxAuthenticationApiModelsRequestExternalAccessRequest")


@_attrs_define
class RobloxAuthenticationApiModelsRequestExternalAccessRequest:
    """
    Attributes:
        authentication_proof (str | Unset):
        identity_provider_platform_type
            (RobloxAuthenticationApiModelsRequestExternalAccessRequestIdentityProviderPlatformType | Unset):  ['Undefined' =
            0, 'Xbox' = 1, 'Playstation' = 2, 'Web' = 3, 'Steam' = 4, 'Android' = 5, 'Ios' = 6, 'MacOs' = 7]
        post_authentication_intent_id (str | Unset):
        supports_link_candidate (bool | Unset):
        supports_challenge (bool | Unset):
        additional_info_payload (RobloxAuthenticationApiModelsRequestExternalAccessRequestAdditionalInfoPayload |
            Unset):
    """

    authentication_proof: str | Unset = UNSET
    identity_provider_platform_type: (
        RobloxAuthenticationApiModelsRequestExternalAccessRequestIdentityProviderPlatformType | Unset
    ) = UNSET
    post_authentication_intent_id: str | Unset = UNSET
    supports_link_candidate: bool | Unset = UNSET
    supports_challenge: bool | Unset = UNSET
    additional_info_payload: RobloxAuthenticationApiModelsRequestExternalAccessRequestAdditionalInfoPayload | Unset = (
        UNSET
    )

    def to_dict(self) -> dict[str, Any]:
        authentication_proof = self.authentication_proof

        identity_provider_platform_type: int | Unset = UNSET
        if not isinstance(self.identity_provider_platform_type, Unset):
            identity_provider_platform_type = self.identity_provider_platform_type.value

        post_authentication_intent_id = self.post_authentication_intent_id

        supports_link_candidate = self.supports_link_candidate

        supports_challenge = self.supports_challenge

        additional_info_payload: dict[str, Any] | Unset = UNSET
        if not isinstance(self.additional_info_payload, Unset):
            additional_info_payload = self.additional_info_payload.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if authentication_proof is not UNSET:
            field_dict["authenticationProof"] = authentication_proof
        if identity_provider_platform_type is not UNSET:
            field_dict["identityProviderPlatformType"] = identity_provider_platform_type
        if post_authentication_intent_id is not UNSET:
            field_dict["postAuthenticationIntentId"] = post_authentication_intent_id
        if supports_link_candidate is not UNSET:
            field_dict["supportsLinkCandidate"] = supports_link_candidate
        if supports_challenge is not UNSET:
            field_dict["supportsChallenge"] = supports_challenge
        if additional_info_payload is not UNSET:
            field_dict["additionalInfoPayload"] = additional_info_payload

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.roblox_authentication_api_models_request_external_access_request_additional_info_payload import (
            RobloxAuthenticationApiModelsRequestExternalAccessRequestAdditionalInfoPayload,  # noqa: PLC0415
        )

        d = dict(src_dict)
        authentication_proof = d.pop("authenticationProof", UNSET)

        _identity_provider_platform_type = d.pop("identityProviderPlatformType", UNSET)
        identity_provider_platform_type: (
            RobloxAuthenticationApiModelsRequestExternalAccessRequestIdentityProviderPlatformType | Unset
        )
        if isinstance(_identity_provider_platform_type, Unset):
            identity_provider_platform_type = UNSET
        else:
            identity_provider_platform_type = (
                RobloxAuthenticationApiModelsRequestExternalAccessRequestIdentityProviderPlatformType(
                    _identity_provider_platform_type
                )
            )

        post_authentication_intent_id = d.pop("postAuthenticationIntentId", UNSET)

        supports_link_candidate = d.pop("supportsLinkCandidate", UNSET)

        supports_challenge = d.pop("supportsChallenge", UNSET)

        _additional_info_payload = d.pop("additionalInfoPayload", UNSET)
        additional_info_payload: RobloxAuthenticationApiModelsRequestExternalAccessRequestAdditionalInfoPayload | Unset
        if isinstance(_additional_info_payload, Unset):
            additional_info_payload = UNSET
        else:
            additional_info_payload = (
                RobloxAuthenticationApiModelsRequestExternalAccessRequestAdditionalInfoPayload.from_dict(
                    _additional_info_payload
                )
            )

        roblox_authentication_api_models_request_external_access_request = cls(
            authentication_proof=authentication_proof,
            identity_provider_platform_type=identity_provider_platform_type,
            post_authentication_intent_id=post_authentication_intent_id,
            supports_link_candidate=supports_link_candidate,
            supports_challenge=supports_challenge,
            additional_info_payload=additional_info_payload,
        )

        return roblox_authentication_api_models_request_external_access_request
