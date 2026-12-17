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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 45}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-scopes': [{'name': 'universe.place.luau-execution-session:write', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Luau Execution'}
"""


from ...models.create_game_server_task_request import CreateGameServerTaskRequest
from ...models.dmaas_problem_details import DmaasProblemDetails
from ...models.game_server_task_response import GameServerTaskResponse
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    place_id: int,
    job_id: str,
    *,
    body: CreateGameServerTaskRequest | CreateGameServerTaskRequest | CreateGameServerTaskRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/game-runtime/v1/universes/{universe_id}/places/{place_id}/game-servers/{job_id}/tasks".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            job_id=quote(str(job_id), safe=""),
        ),
    }

    if isinstance(body, CreateGameServerTaskRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateGameServerTaskRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CreateGameServerTaskRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DmaasProblemDetails | GameServerTaskResponse | None:
    if response.status_code == 201:
        response_201 = GameServerTaskResponse.from_dict(response.json())

        return response_201

    if response.status_code == 429:
        response_429 = DmaasProblemDetails.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DmaasProblemDetails | GameServerTaskResponse]:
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
    *,
    client: AuthenticatedClient,
    body: CreateGameServerTaskRequest | CreateGameServerTaskRequest | CreateGameServerTaskRequest | Unset = UNSET,
) -> Response[DmaasProblemDetails | GameServerTaskResponse]:
    """Submit a script task to a GameServer


    Authorization scope forwarding: a task submitted with an API key to a `TEAM_CREATE` server uses
    the scopes on that key to authorize its calls to Roblox cloud services, both calls made through
    `HttpService` and calls made by engine APIs that are backed by a Roblox cloud service. Engine API
    coverage starts with `SavePlaceAsync` (which needs the `universe:write` and
    `universe:publish` scopes) and will expand over time, so the calls an existing API key authorizes
    can
    grow without any change on your side. For example, if your API key also has the
    `universe.data-stores:write` scope, scripts run with it will be authorized to make mutating
    `DataStoreService` calls once coverage includes `DataStoreService`. Follow the principle of least
    privilege: give the API key you use here only the scopes you want forwarded to your scripts. Team
    Create
    tasks submitted with an API key need a user-owned API key. Tasks on `TEAM_TEST` servers don't
    forward
    scopes.

    Args:
        universe_id (int):
        place_id (int):
        job_id (str):
        body (CreateGameServerTaskRequest | Unset):
        body (CreateGameServerTaskRequest | Unset):
        body (CreateGameServerTaskRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasProblemDetails | GameServerTaskResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        job_id=job_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    place_id: int,
    job_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateGameServerTaskRequest | CreateGameServerTaskRequest | CreateGameServerTaskRequest | Unset = UNSET,
) -> DmaasProblemDetails | GameServerTaskResponse | None:
    """Submit a script task to a GameServer


    Authorization scope forwarding: a task submitted with an API key to a `TEAM_CREATE` server uses
    the scopes on that key to authorize its calls to Roblox cloud services, both calls made through
    `HttpService` and calls made by engine APIs that are backed by a Roblox cloud service. Engine API
    coverage starts with `SavePlaceAsync` (which needs the `universe:write` and
    `universe:publish` scopes) and will expand over time, so the calls an existing API key authorizes
    can
    grow without any change on your side. For example, if your API key also has the
    `universe.data-stores:write` scope, scripts run with it will be authorized to make mutating
    `DataStoreService` calls once coverage includes `DataStoreService`. Follow the principle of least
    privilege: give the API key you use here only the scopes you want forwarded to your scripts. Team
    Create
    tasks submitted with an API key need a user-owned API key. Tasks on `TEAM_TEST` servers don't
    forward
    scopes.

    Args:
        universe_id (int):
        place_id (int):
        job_id (str):
        body (CreateGameServerTaskRequest | Unset):
        body (CreateGameServerTaskRequest | Unset):
        body (CreateGameServerTaskRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasProblemDetails | GameServerTaskResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        job_id=job_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    place_id: int,
    job_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateGameServerTaskRequest | CreateGameServerTaskRequest | CreateGameServerTaskRequest | Unset = UNSET,
) -> Response[DmaasProblemDetails | GameServerTaskResponse]:
    """Submit a script task to a GameServer


    Authorization scope forwarding: a task submitted with an API key to a `TEAM_CREATE` server uses
    the scopes on that key to authorize its calls to Roblox cloud services, both calls made through
    `HttpService` and calls made by engine APIs that are backed by a Roblox cloud service. Engine API
    coverage starts with `SavePlaceAsync` (which needs the `universe:write` and
    `universe:publish` scopes) and will expand over time, so the calls an existing API key authorizes
    can
    grow without any change on your side. For example, if your API key also has the
    `universe.data-stores:write` scope, scripts run with it will be authorized to make mutating
    `DataStoreService` calls once coverage includes `DataStoreService`. Follow the principle of least
    privilege: give the API key you use here only the scopes you want forwarded to your scripts. Team
    Create
    tasks submitted with an API key need a user-owned API key. Tasks on `TEAM_TEST` servers don't
    forward
    scopes.

    Args:
        universe_id (int):
        place_id (int):
        job_id (str):
        body (CreateGameServerTaskRequest | Unset):
        body (CreateGameServerTaskRequest | Unset):
        body (CreateGameServerTaskRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasProblemDetails | GameServerTaskResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        job_id=job_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    place_id: int,
    job_id: str,
    *,
    client: AuthenticatedClient,
    body: CreateGameServerTaskRequest | CreateGameServerTaskRequest | CreateGameServerTaskRequest | Unset = UNSET,
) -> DmaasProblemDetails | GameServerTaskResponse | None:
    """Submit a script task to a GameServer


    Authorization scope forwarding: a task submitted with an API key to a `TEAM_CREATE` server uses
    the scopes on that key to authorize its calls to Roblox cloud services, both calls made through
    `HttpService` and calls made by engine APIs that are backed by a Roblox cloud service. Engine API
    coverage starts with `SavePlaceAsync` (which needs the `universe:write` and
    `universe:publish` scopes) and will expand over time, so the calls an existing API key authorizes
    can
    grow without any change on your side. For example, if your API key also has the
    `universe.data-stores:write` scope, scripts run with it will be authorized to make mutating
    `DataStoreService` calls once coverage includes `DataStoreService`. Follow the principle of least
    privilege: give the API key you use here only the scopes you want forwarded to your scripts. Team
    Create
    tasks submitted with an API key need a user-owned API key. Tasks on `TEAM_TEST` servers don't
    forward
    scopes.

    Args:
        universe_id (int):
        place_id (int):
        job_id (str):
        body (CreateGameServerTaskRequest | Unset):
        body (CreateGameServerTaskRequest | Unset):
        body (CreateGameServerTaskRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasProblemDetails | GameServerTaskResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            job_id=job_id,
            client=client,
            body=body,
        )
    ).parsed
