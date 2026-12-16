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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 50}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 50}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Observability'}
"""


from ...models.action_result import ActionResult
from ...models.get_session_places_with_versions_response import GetSessionPlacesWithVersionsResponse


def _get_kwargs(
    universe_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/universe-session-metadata-service/v1/universes/{universe_id}/places".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ActionResult | GetSessionPlacesWithVersionsResponse | None:
    if response.status_code == 200:
        response_200 = GetSessionPlacesWithVersionsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ActionResult.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ActionResult.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ActionResult.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = ActionResult.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ActionResult | GetSessionPlacesWithVersionsResponse]:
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
) -> Response[ActionResult | GetSessionPlacesWithVersionsResponse]:
    """Returns the places of a universe that have play sessions, each with the versions that were played.

     Covers the last 30 days. Places are listed most played first, and a place with no sessions
    in that window is omitted. At most 1000 places are returned. Each place includes at most
    100 of its most-played versions, listed from newest to oldest.

    `placeId` is a string. `placeName` is empty when no name is available, and
    `InGameCreated` for a place created while the experience is running.

    A `universeId` of 0 or less returns 400. A request with no authenticated user returns
    401. A user who cannot edit the universe returns 403.

    Args:
        universe_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActionResult | GetSessionPlacesWithVersionsResponse]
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
) -> ActionResult | GetSessionPlacesWithVersionsResponse | None:
    """Returns the places of a universe that have play sessions, each with the versions that were played.

     Covers the last 30 days. Places are listed most played first, and a place with no sessions
    in that window is omitted. At most 1000 places are returned. Each place includes at most
    100 of its most-played versions, listed from newest to oldest.

    `placeId` is a string. `placeName` is empty when no name is available, and
    `InGameCreated` for a place created while the experience is running.

    A `universeId` of 0 or less returns 400. A request with no authenticated user returns
    401. A user who cannot edit the universe returns 403.

    Args:
        universe_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActionResult | GetSessionPlacesWithVersionsResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[ActionResult | GetSessionPlacesWithVersionsResponse]:
    """Returns the places of a universe that have play sessions, each with the versions that were played.

     Covers the last 30 days. Places are listed most played first, and a place with no sessions
    in that window is omitted. At most 1000 places are returned. Each place includes at most
    100 of its most-played versions, listed from newest to oldest.

    `placeId` is a string. `placeName` is empty when no name is available, and
    `InGameCreated` for a place created while the experience is running.

    A `universeId` of 0 or less returns 400. A request with no authenticated user returns
    401. A user who cannot edit the universe returns 403.

    Args:
        universe_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActionResult | GetSessionPlacesWithVersionsResponse]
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
) -> ActionResult | GetSessionPlacesWithVersionsResponse | None:
    """Returns the places of a universe that have play sessions, each with the versions that were played.

     Covers the last 30 days. Places are listed most played first, and a place with no sessions
    in that window is omitted. At most 1000 places are returned. Each place includes at most
    100 of its most-played versions, listed from newest to oldest.

    `placeId` is a string. `placeName` is empty when no name is available, and
    `InGameCreated` for a place created while the experience is running.

    A `universeId` of 0 or less returns 400. A request with no authenticated user returns
    401. A user who cannot edit the universe returns 403.

    Args:
        universe_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActionResult | GetSessionPlacesWithVersionsResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
        )
    ).parsed
