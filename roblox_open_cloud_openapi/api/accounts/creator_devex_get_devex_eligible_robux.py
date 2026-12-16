from http import HTTPStatus
from typing import TYPE_CHECKING, Any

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
from ...types import Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'devex:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


from ...models.creator_devex_data_service_error_response import CreatorDevexDataServiceErrorResponse
from ...models.get_creator_devex_eligible_robux_response import GetCreatorDevexEligibleRobuxResponse


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/creator-devex-data-service/v1/devexEligibleRobux",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse | None:
    if response.status_code == 200:
        response_200 = GetCreatorDevexEligibleRobuxResponse.from_dict(response.text)

        return response_200

    if response.status_code == 401:
        response_401 = CreatorDevexDataServiceErrorResponse.from_dict(response.text)

        return response_401

    if response.status_code == 403:
        response_403 = CreatorDevexDataServiceErrorResponse.from_dict(response.text)

        return response_403

    if response.status_code == 500:
        response_500 = CreatorDevexDataServiceErrorResponse.from_dict(response.text)

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse]:
    """GetDevexEligibleRobux for authenticated user.
    This data is delayed due to needing redshift data via powerhouse and frost

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse | None:
    """GetDevexEligibleRobux for authenticated user.
    This data is delayed due to needing redshift data via powerhouse and frost

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse]:
    """GetDevexEligibleRobux for authenticated user.
    This data is delayed due to needing redshift data via powerhouse and frost

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse | None:
    """GetDevexEligibleRobux for authenticated user.
    This data is delayed due to needing redshift data via powerhouse and frost

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatorDevexDataServiceErrorResponse | GetCreatorDevexEligibleRobuxResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
