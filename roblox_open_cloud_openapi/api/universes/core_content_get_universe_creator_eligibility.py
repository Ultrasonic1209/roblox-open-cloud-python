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
from ...types import Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe.publish-eligibility:read', 'targetResourceSpecifier': 'universe-eligibility', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.core_content_api_error_response import CoreContentApiErrorResponse
from ...models.get_universe_creator_eligibility_response import GetUniverseCreatorEligibilityResponse


def _get_kwargs(
    universe_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/core-content/v1/universe-eligibility/{universe_id}/creator-eligibility".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse | None:
    if response.status_code == 200:
        response_200 = GetUniverseCreatorEligibilityResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = CoreContentApiErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = CoreContentApiErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse]:
    """Get the creator eligibility for the owner of a universe.
    Requires either GranularEdit access or ViewAnalytics access on the universe for the acting user.

    Args:
        universe_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
) -> CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse | None:
    """Get the creator eligibility for the owner of a universe.
    Requires either GranularEdit access or ViewAnalytics access on the universe for the acting user.

    Args:
        universe_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse]:
    """Get the creator eligibility for the owner of a universe.
    Requires either GranularEdit access or ViewAnalytics access on the universe for the acting user.

    Args:
        universe_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
) -> CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse | None:
    """Get the creator eligibility for the owner of a universe.
    Requires either GranularEdit access or ViewAnalytics access on the universe for the acting user.

    Args:
        universe_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CoreContentApiErrorResponse | GetUniverseCreatorEligibilityResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
        )
    ).parsed
