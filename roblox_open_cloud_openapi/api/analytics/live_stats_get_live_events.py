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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'SECOND', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'SECOND', 'maxInPeriod': 100}, 'perIpOauth2Override': {'period': 'SECOND', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.analytics:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Analytics'}
"""


from ...models.get_live_events_response import GetLiveEventsResponse
from ...models.recommended_event_type import RecommendedEventType
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    event_type: RecommendedEventType,
    page_size: int | Unset = 100,
    page_token: str | Unset = "",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_event_type = event_type.value
    params["eventType"] = json_event_type

    params["pageSize"] = page_size

    params["pageToken"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/creator-recommended-events-api/v1/live-stats/universes/{universe_id}".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> GetLiveEventsResponse | None:
    if response.status_code == 200:
        response_200 = GetLiveEventsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetLiveEventsResponse]:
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
    event_type: RecommendedEventType,
    page_size: int | Unset = 100,
    page_token: str | Unset = "",
) -> Response[GetLiveEventsResponse]:
    """GetLiveEvents gets the most recent events of an event type for a universe.

    Args:
        universe_id (int):
        event_type (RecommendedEventType): The event type to use as filter for API requests.
        page_size (int | Unset):  Default: 100.
        page_token (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetLiveEventsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        event_type=event_type,
        page_size=page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    event_type: RecommendedEventType,
    page_size: int | Unset = 100,
    page_token: str | Unset = "",
) -> GetLiveEventsResponse | None:
    """GetLiveEvents gets the most recent events of an event type for a universe.

    Args:
        universe_id (int):
        event_type (RecommendedEventType): The event type to use as filter for API requests.
        page_size (int | Unset):  Default: 100.
        page_token (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetLiveEventsResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        event_type=event_type,
        page_size=page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    event_type: RecommendedEventType,
    page_size: int | Unset = 100,
    page_token: str | Unset = "",
) -> Response[GetLiveEventsResponse]:
    """GetLiveEvents gets the most recent events of an event type for a universe.

    Args:
        universe_id (int):
        event_type (RecommendedEventType): The event type to use as filter for API requests.
        page_size (int | Unset):  Default: 100.
        page_token (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetLiveEventsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        event_type=event_type,
        page_size=page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    event_type: RecommendedEventType,
    page_size: int | Unset = 100,
    page_token: str | Unset = "",
) -> GetLiveEventsResponse | None:
    """GetLiveEvents gets the most recent events of an event type for a universe.

    Args:
        universe_id (int):
        event_type (RecommendedEventType): The event type to use as filter for API requests.
        page_size (int | Unset):  Default: 100.
        page_token (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetLiveEventsResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            event_type=event_type,
            page_size=page_size,
            page_token=page_token,
        )
    ).parsed
