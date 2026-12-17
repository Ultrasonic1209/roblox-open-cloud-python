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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 45}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-scopes': [{'name': 'universe.place.luau-execution-session:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Luau Execution'}
"""


from ...models.dmaas_problem_details import DmaasProblemDetails
from ...models.game_server_task_logs_response import GameServerTaskLogsResponse


def _get_kwargs(
    universe_id: int,
    place_id: int,
    job_id: str,
    task_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/game-runtime/v1/universes/{universe_id}/places/{place_id}/game-servers/{job_id}/tasks/{task_id}/logs".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            job_id=quote(str(job_id), safe=""),
            task_id=quote(str(task_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DmaasProblemDetails | GameServerTaskLogsResponse | None:
    if response.status_code == 200:
        response_200 = GameServerTaskLogsResponse.from_dict(response.json())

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
) -> Response[DmaasProblemDetails | GameServerTaskLogsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    place_id: int,
    job_id: str,
    task_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DmaasProblemDetails | GameServerTaskLogsResponse]:
    """Get logs for a script task

    Args:
        universe_id (int):
        place_id (int):
        job_id (str):
        task_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasProblemDetails | GameServerTaskLogsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        job_id=job_id,
        task_id=task_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    place_id: int,
    job_id: str,
    task_id: str,
    *,
    client: AuthenticatedClient,
) -> DmaasProblemDetails | GameServerTaskLogsResponse | None:
    """Get logs for a script task

    Args:
        universe_id (int):
        place_id (int):
        job_id (str):
        task_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasProblemDetails | GameServerTaskLogsResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        job_id=job_id,
        task_id=task_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    place_id: int,
    job_id: str,
    task_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DmaasProblemDetails | GameServerTaskLogsResponse]:
    """Get logs for a script task

    Args:
        universe_id (int):
        place_id (int):
        job_id (str):
        task_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasProblemDetails | GameServerTaskLogsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        job_id=job_id,
        task_id=task_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    place_id: int,
    job_id: str,
    task_id: str,
    *,
    client: AuthenticatedClient,
) -> DmaasProblemDetails | GameServerTaskLogsResponse | None:
    """Get logs for a script task

    Args:
        universe_id (int):
        place_id (int):
        job_id (str):
        task_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasProblemDetails | GameServerTaskLogsResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            job_id=job_id,
            task_id=task_id,
            client=client,
        )
    ).parsed
