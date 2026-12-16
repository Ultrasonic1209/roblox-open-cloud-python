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
{'x-roblox-stability': 'STABLE', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 300}}, 'x-roblox-scopes': [{'name': 'universe:write', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.restart_universe_servers_request import RestartUniverseServersRequest
from ...models.restart_universe_servers_response import RestartUniverseServersResponse
from ...types import Unset


def _get_kwargs(
    universe_id: str,
    *,
    body: RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/cloud/v2/universes/{universe_id}:restartServers".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    if isinstance(body, RestartUniverseServersRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, RestartUniverseServersRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RestartUniverseServersRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, RestartUniverseServersRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RestartUniverseServersResponse | None:
    if response.status_code == 200:
        response_200 = RestartUniverseServersResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RestartUniverseServersResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    body: RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | Unset = UNSET,
) -> Response[RestartUniverseServersResponse]:
    """Restart Universe Servers

     Restarts active servers for a specific universe. Defaults to only
    restarting servers running older versions, but can be configured to restart
    all servers regardless of version. Used for releasing experience updates.

    Args:
        universe_id (str):
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RestartUniverseServersResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    body: RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | Unset = UNSET,
) -> RestartUniverseServersResponse | None:
    """Restart Universe Servers

     Restarts active servers for a specific universe. Defaults to only
    restarting servers running older versions, but can be configured to restart
    all servers regardless of version. Used for releasing experience updates.

    Args:
        universe_id (str):
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RestartUniverseServersResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    body: RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | Unset = UNSET,
) -> Response[RestartUniverseServersResponse]:
    """Restart Universe Servers

     Restarts active servers for a specific universe. Defaults to only
    restarting servers running older versions, but can be configured to restart
    all servers regardless of version. Used for releasing experience updates.

    Args:
        universe_id (str):
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RestartUniverseServersResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    body: RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | RestartUniverseServersRequest
    | Unset = UNSET,
) -> RestartUniverseServersResponse | None:
    """Restart Universe Servers

     Restarts active servers for a specific universe. Defaults to only
    restarting servers running older versions, but can be configured to restart
    all servers regardless of version. Used for releasing experience updates.

    Args:
        universe_id (str):
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.
        body (RestartUniverseServersRequest | Unset): Restarts all of the universe's servers.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RestartUniverseServersResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            body=body,
        )
    ).parsed
