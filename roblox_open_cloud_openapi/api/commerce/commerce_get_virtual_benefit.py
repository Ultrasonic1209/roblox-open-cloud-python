from http import HTTPStatus
from typing import TYPE_CHECKING, Any
from urllib.parse import quote

if TYPE_CHECKING:
    import httpx2 as httpx
else:
    try:
        import httpx2 as httpx
    except ModuleNotFoundError:
        try:
            import httpx
        except ModuleNotFoundError:
            raise RuntimeError(
                "This module requires the httpx2 package to be installed.\n"
                "You can install it with:\n"
                "    $ pip install httpx2\n"
            ) from None


from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 120}}, 'x-roblox-scopes': [{'name': 'universe.commerce-product:read', 'targetResourceSpecifier': 'experiences', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Commerce'}
"""


from ...models.commerce_api_models_responses_error_response import CommerceApiModelsResponsesErrorResponse
from ...models.commerce_api_models_responses_get_virtual_benefit_response import (
    CommerceApiModelsResponsesGetVirtualBenefitResponse,
)
from ...models.commerce_common_enums_grantable_type import CommerceCommonEnumsGrantableType
from ...types import Unset


def _get_kwargs(
    experience_id: int,
    asset_id: str,
    *,
    benefit_type: CommerceCommonEnumsGrantableType | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_benefit_type: int | Unset = UNSET
    if not isinstance(benefit_type, Unset):
        json_benefit_type = benefit_type.value

    params["benefitType"] = json_benefit_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/commerce/v1/experiences/{experience_id}/commerce-products/virtual-benefits/{asset_id}".format(
            experience_id=quote(str(experience_id), safe=""),
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse | None:
    if response.status_code == 200:
        response_200 = CommerceApiModelsResponsesGetVirtualBenefitResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    experience_id: int,
    asset_id: str,
    *,
    client: AuthenticatedClient,
    benefit_type: CommerceCommonEnumsGrantableType | Unset = UNSET,
) -> Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse]:
    """Get the details of a virtual benefit by asset id.

    Args:
        experience_id (int):
        asset_id (str):
        benefit_type (CommerceCommonEnumsGrantableType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        asset_id=asset_id,
        benefit_type=benefit_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    experience_id: int,
    asset_id: str,
    *,
    client: AuthenticatedClient,
    benefit_type: CommerceCommonEnumsGrantableType | Unset = UNSET,
) -> CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse | None:
    """Get the details of a virtual benefit by asset id.

    Args:
        experience_id (int):
        asset_id (str):
        benefit_type (CommerceCommonEnumsGrantableType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse
    """

    return sync_detailed(
        experience_id=experience_id,
        asset_id=asset_id,
        client=client,
        benefit_type=benefit_type,
    ).parsed


async def asyncio_detailed(
    experience_id: int,
    asset_id: str,
    *,
    client: AuthenticatedClient,
    benefit_type: CommerceCommonEnumsGrantableType | Unset = UNSET,
) -> Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse]:
    """Get the details of a virtual benefit by asset id.

    Args:
        experience_id (int):
        asset_id (str):
        benefit_type (CommerceCommonEnumsGrantableType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        asset_id=asset_id,
        benefit_type=benefit_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    experience_id: int,
    asset_id: str,
    *,
    client: AuthenticatedClient,
    benefit_type: CommerceCommonEnumsGrantableType | Unset = UNSET,
) -> CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse | None:
    """Get the details of a virtual benefit by asset id.

    Args:
        experience_id (int):
        asset_id (str):
        benefit_type (CommerceCommonEnumsGrantableType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesGetVirtualBenefitResponse
    """

    return (
        await asyncio_detailed(
            experience_id=experience_id,
            asset_id=asset_id,
            client=client,
            benefit_type=benefit_type,
        )
    ).parsed
