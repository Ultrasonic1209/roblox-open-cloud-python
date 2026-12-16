from http import HTTPStatus
from typing import TYPE_CHECKING, Any, cast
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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 500}}, 'x-roblox-scopes': [{'name': 'legacy-universe:manage'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Localization', 'x-roblox-alternative-for': [{'httpMethod': 'POST', 'path': '/v1/autolocalization/games/{gameId}/autolocalizationtable', 'hostname': 'gameinternationalization.roblox.com'}, {'httpMethod': 'POST', 'path': '/v1/autolocalization/games/{gameId}/autolocalizationtable', 'hostname': 'localizationtables.roblox.com'}]}
"""


from ...models.roblox_localization_tables_api_game_autolocalization_information_response import (
    RobloxLocalizationTablesApiGameAutolocalizationInformationResponse,
)


def _get_kwargs(
    game_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/legacy-localization-tables/v1/autolocalization/games/{game_id}/autolocalizationtable".format(
            game_id=quote(str(game_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse | None:
    if response.status_code == 200:
        response_200 = RobloxLocalizationTablesApiGameAutolocalizationInformationResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    game_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse]:
    """Gets the auto-localization table for a game, creating it if it doesn't exist

    Args:
        game_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse]
    """

    kwargs = _get_kwargs(
        game_id=game_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    game_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse | None:
    """Gets the auto-localization table for a game, creating it if it doesn't exist

    Args:
        game_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse
    """

    return sync_detailed(
        game_id=game_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    game_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse]:
    """Gets the auto-localization table for a game, creating it if it doesn't exist

    Args:
        game_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse]
    """

    kwargs = _get_kwargs(
        game_id=game_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    game_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse | None:
    """Gets the auto-localization table for a game, creating it if it doesn't exist

    Args:
        game_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxLocalizationTablesApiGameAutolocalizationInformationResponse
    """

    return (
        await asyncio_detailed(
            game_id=game_id,
            client=client,
        )
    ).parsed
