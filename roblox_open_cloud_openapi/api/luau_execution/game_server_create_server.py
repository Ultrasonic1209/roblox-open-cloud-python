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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 1}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-scopes': [{'name': 'universe.place.luau-execution-session:write', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Luau Execution'}
"""


from ...models.create_game_server_request import CreateGameServerRequest
from ...models.dmaas_problem_details import DmaasProblemDetails
from ...models.game_server_response import GameServerResponse
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    place_id: int,
    place_version: int,
    *,
    body: CreateGameServerRequest | CreateGameServerRequest | CreateGameServerRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/game-runtime/v1/universes/{universe_id}/places/{place_id}/versions/{place_version}/game-servers".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            place_version=quote(str(place_version), safe=""),
        ),
    }

    if isinstance(body, CreateGameServerRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateGameServerRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CreateGameServerRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DmaasProblemDetails | GameServerResponse | None:
    if response.status_code == 201:
        response_201 = GameServerResponse.from_dict(response.json())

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
) -> Response[DmaasProblemDetails | GameServerResponse]:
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
    body: CreateGameServerRequest | CreateGameServerRequest | CreateGameServerRequest | Unset = UNSET,
) -> Response[DmaasProblemDetails | GameServerResponse]:
    """Create a new GameServer (provisions a game server instance).


    For `TEAM_CREATE`, no place version can be given and the create response reports
    `placeVersion` 0. Later gets and lists report the version server management currently reports
    for the server, which has been observed to stay at the version it opened with after Studio saves
    newer
    versions. The `versions/{n}` segment of the returned `path` follows it, so it differs from the
    create response's `versions/0`.
    Tasks submitted with an API key to a `TEAM_CREATE` server use the scopes on that key to
    authorize their calls to Roblox cloud services; see the task create endpoint for how scope
    forwarding
    works.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        body (CreateGameServerRequest | Unset):
        body (CreateGameServerRequest | Unset):
        body (CreateGameServerRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasProblemDetails | GameServerResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        body=body,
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
    body: CreateGameServerRequest | CreateGameServerRequest | CreateGameServerRequest | Unset = UNSET,
) -> DmaasProblemDetails | GameServerResponse | None:
    """Create a new GameServer (provisions a game server instance).


    For `TEAM_CREATE`, no place version can be given and the create response reports
    `placeVersion` 0. Later gets and lists report the version server management currently reports
    for the server, which has been observed to stay at the version it opened with after Studio saves
    newer
    versions. The `versions/{n}` segment of the returned `path` follows it, so it differs from the
    create response's `versions/0`.
    Tasks submitted with an API key to a `TEAM_CREATE` server use the scopes on that key to
    authorize their calls to Roblox cloud services; see the task create endpoint for how scope
    forwarding
    works.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        body (CreateGameServerRequest | Unset):
        body (CreateGameServerRequest | Unset):
        body (CreateGameServerRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasProblemDetails | GameServerResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    place_id: int,
    place_version: int,
    *,
    client: AuthenticatedClient,
    body: CreateGameServerRequest | CreateGameServerRequest | CreateGameServerRequest | Unset = UNSET,
) -> Response[DmaasProblemDetails | GameServerResponse]:
    """Create a new GameServer (provisions a game server instance).


    For `TEAM_CREATE`, no place version can be given and the create response reports
    `placeVersion` 0. Later gets and lists report the version server management currently reports
    for the server, which has been observed to stay at the version it opened with after Studio saves
    newer
    versions. The `versions/{n}` segment of the returned `path` follows it, so it differs from the
    create response's `versions/0`.
    Tasks submitted with an API key to a `TEAM_CREATE` server use the scopes on that key to
    authorize their calls to Roblox cloud services; see the task create endpoint for how scope
    forwarding
    works.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        body (CreateGameServerRequest | Unset):
        body (CreateGameServerRequest | Unset):
        body (CreateGameServerRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasProblemDetails | GameServerResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        place_version=place_version,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    place_id: int,
    place_version: int,
    *,
    client: AuthenticatedClient,
    body: CreateGameServerRequest | CreateGameServerRequest | CreateGameServerRequest | Unset = UNSET,
) -> DmaasProblemDetails | GameServerResponse | None:
    """Create a new GameServer (provisions a game server instance).


    For `TEAM_CREATE`, no place version can be given and the create response reports
    `placeVersion` 0. Later gets and lists report the version server management currently reports
    for the server, which has been observed to stay at the version it opened with after Studio saves
    newer
    versions. The `versions/{n}` segment of the returned `path` follows it, so it differs from the
    create response's `versions/0`.
    Tasks submitted with an API key to a `TEAM_CREATE` server use the scopes on that key to
    authorize their calls to Roblox cloud services; see the task create endpoint for how scope
    forwarding
    works.

    Args:
        universe_id (int):
        place_id (int):
        place_version (int):
        body (CreateGameServerRequest | Unset):
        body (CreateGameServerRequest | Unset):
        body (CreateGameServerRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasProblemDetails | GameServerResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            place_version=place_version,
            client=client,
            body=body,
        )
    ).parsed
