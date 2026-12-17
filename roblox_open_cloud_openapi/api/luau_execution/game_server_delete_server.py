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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 45}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-scopes': [{'name': 'universe.place.luau-execution-session:write', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Luau Execution'}
"""


from ...models.delete_game_server_response import DeleteGameServerResponse
from ...models.dmaas_problem_details import DmaasProblemDetails


def _get_kwargs(
    universe_id: int,
    place_id: int,
    place_version: int,
    job_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/game-runtime/v1/universes/{universe_id}/places/{place_id}/versions/{place_version}/game-servers/{job_id}".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            place_version=quote(str(place_version), safe=""),
            job_id=quote(str(job_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeleteGameServerResponse | DmaasProblemDetails | None:
    if response.status_code == 200:
        response_200 = DeleteGameServerResponse.from_dict(response.json())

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
) -> Response[DeleteGameServerResponse | DmaasProblemDetails]:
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
    job_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DeleteGameServerResponse | DmaasProblemDetails]:
    """Stop a GameServer.


    For a few seconds after create, this can return 404 while the server registers;
    retry with backoff for up to a minute.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        job_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteGameServerResponse | DmaasProblemDetails]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        job_id=job_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    place_id: int,
    place_version: int,
    job_id: str,
    *,
    client: AuthenticatedClient,
) -> DeleteGameServerResponse | DmaasProblemDetails | None:
    """Stop a GameServer.


    For a few seconds after create, this can return 404 while the server registers;
    retry with backoff for up to a minute.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        job_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteGameServerResponse | DmaasProblemDetails
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        job_id=job_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    place_id: int,
    place_version: int,
    job_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DeleteGameServerResponse | DmaasProblemDetails]:
    """Stop a GameServer.


    For a few seconds after create, this can return 404 while the server registers;
    retry with backoff for up to a minute.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        job_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeleteGameServerResponse | DmaasProblemDetails]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        job_id=job_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    place_id: int,
    place_version: int,
    job_id: str,
    *,
    client: AuthenticatedClient,
) -> DeleteGameServerResponse | DmaasProblemDetails | None:
    """Stop a GameServer.


    For a few seconds after create, this can return 404 while the server registers;
    retry with backoff for up to a minute.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        job_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeleteGameServerResponse | DmaasProblemDetails
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            place_version=place_version,
            job_id=job_id,
            client=client,
        )
    ).parsed
