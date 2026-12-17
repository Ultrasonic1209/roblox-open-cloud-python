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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 45}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-scopes': [{'name': 'universe.place.luau-execution-session:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Luau Execution'}
"""


from ...models.dmaas_list_game_servers_response import DmaasListGameServersResponse
from ...models.dmaas_problem_details import DmaasProblemDetails
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    place_id: int,
    place_version: int,
    *,
    page_token: str | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["pageToken"] = page_token

    params["maxPageSize"] = max_page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/game-runtime/v1/universes/{universe_id}/places/{place_id}/versions/{place_version}/game-servers".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            place_version=quote(str(place_version), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DmaasListGameServersResponse | DmaasProblemDetails | None:
    if response.status_code == 200:
        response_200 = DmaasListGameServersResponse.from_dict(response.json())

        return response_200

    if response.status_code == 429:
        response_429 = DmaasProblemDetails.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DmaasListGameServersResponse | DmaasProblemDetails]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    place_id: int,
    place_version: int,
    *,
    client: AuthenticatedClient,
    page_token: str | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
) -> Response[DmaasListGameServersResponse | DmaasProblemDetails]:
    """List active GameServers for a place, optionally scoped to a specific place version. Paginated:
    pass the previous response's `nextPageToken` back as `pageToken` until it is absent.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        page_token (str | Unset):
        max_page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasListGameServersResponse | DmaasProblemDetails]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        page_token=page_token,
        max_page_size=max_page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    place_id: int,
    place_version: int,
    *,
    client: AuthenticatedClient,
    page_token: str | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
) -> DmaasListGameServersResponse | DmaasProblemDetails | None:
    """List active GameServers for a place, optionally scoped to a specific place version. Paginated:
    pass the previous response's `nextPageToken` back as `pageToken` until it is absent.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        page_token (str | Unset):
        max_page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasListGameServersResponse | DmaasProblemDetails
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        client=client,
        page_token=page_token,
        max_page_size=max_page_size,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    place_id: int,
    place_version: int,
    *,
    client: AuthenticatedClient,
    page_token: str | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
) -> Response[DmaasListGameServersResponse | DmaasProblemDetails]:
    """List active GameServers for a place, optionally scoped to a specific place version. Paginated:
    pass the previous response's `nextPageToken` back as `pageToken` until it is absent.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        page_token (str | Unset):
        max_page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasListGameServersResponse | DmaasProblemDetails]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        page_token=page_token,
        max_page_size=max_page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    place_id: int,
    place_version: int,
    *,
    client: AuthenticatedClient,
    page_token: str | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
) -> DmaasListGameServersResponse | DmaasProblemDetails | None:
    """List active GameServers for a place, optionally scoped to a specific place version. Paginated:
    pass the previous response's `nextPageToken` back as `pageToken` until it is absent.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        page_token (str | Unset):
        max_page_size (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasListGameServersResponse | DmaasProblemDetails
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            place_version=place_version,
            client=client,
            page_token=page_token,
            max_page_size=max_page_size,
        )
    ).parsed
