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
from ...types import UNSET, Response

"""
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Localization'}
"""


from ...models.roblox_game_internationalization_api_associate_localization_tables_to_game_request import (
    RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest,
)
from ...models.roblox_game_internationalization_api_associate_localization_tables_to_game_response import (
    RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse,
)


def _get_kwargs(
    game_id: int,
    *,
    body: RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://gameinternationalization.roblox.com/v1/localizationtable/gametables/{game_id}".format(
            game_id=quote(str(game_id), safe=""),
        ),
    }

    if isinstance(body, RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse.from_dict(
            response.json()
        )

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
) -> Response[Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse]:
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
    body: RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse]:
    """
    Args:
        game_id (int):
        body (RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):
        body (RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse]
    """

    kwargs = _get_kwargs(
        game_id=game_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    game_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse | None:
    """
    Args:
        game_id (int):
        body (RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):
        body (RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse
    """

    return sync_detailed(
        game_id=game_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    game_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse]:
    """
    Args:
        game_id (int):
        body (RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):
        body (RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse]
    """

    kwargs = _get_kwargs(
        game_id=game_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    game_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest
    | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse | None:
    """
    Args:
        game_id (int):
        body (RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):
        body (RobloxGameInternationalizationApiAssociateLocalizationTablesToGameRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiAssociateLocalizationTablesToGameResponse
    """

    return (
        await asyncio_detailed(
            game_id=game_id,
            client=client,
            body=body,
        )
    ).parsed
