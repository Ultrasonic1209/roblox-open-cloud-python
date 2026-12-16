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
from ...types import UNSET, Response

"""
{'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/server-management/v1/universes/{universeId}/restarts', 'httpMethod': 'GET', 'description': 'List server restart statuses using the universe ID in the URL instead of a query parameter.', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/observability#Restarts_ListRestartStatuses'}], 'x-roblox-stability': 'BETA', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Matchmaking'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.get_update_status_response import GetUpdateStatusResponse
from ...types import Unset


def _get_kwargs(
    *,
    universe_id: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["universeId"] = universe_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/matchmaking-api/v1/game-instances/get-update-status",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetUpdateStatusResponse | None:
    if response.status_code == 200:
        response_200 = GetUpdateStatusResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetUpdateStatusResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/matchmaking#get_matchmaking_api_v1_game_instances_get_update_status"
)
def sync_detailed(
    *,
    client: AuthenticatedClient,
    universe_id: int | Unset = UNSET,
) -> Response[GetUpdateStatusResponse]:
    """Get the rollout status of an update

    Args:
        universe_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetUpdateStatusResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/matchmaking#get_matchmaking_api_v1_game_instances_get_update_status"
)
def sync(
    *,
    client: AuthenticatedClient,
    universe_id: int | Unset = UNSET,
) -> GetUpdateStatusResponse | None:
    """Get the rollout status of an update

    Args:
        universe_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetUpdateStatusResponse
    """

    return sync_detailed(
        client=client,
        universe_id=universe_id,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/matchmaking#get_matchmaking_api_v1_game_instances_get_update_status"
)
async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    universe_id: int | Unset = UNSET,
) -> Response[GetUpdateStatusResponse]:
    """Get the rollout status of an update

    Args:
        universe_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetUpdateStatusResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/matchmaking#get_matchmaking_api_v1_game_instances_get_update_status"
)
async def asyncio(
    *,
    client: AuthenticatedClient,
    universe_id: int | Unset = UNSET,
) -> GetUpdateStatusResponse | None:
    """Get the rollout status of an update

    Args:
        universe_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetUpdateStatusResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            universe_id=universe_id,
        )
    ).parsed
