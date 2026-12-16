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


from ...client import AuthenticatedClient, Client
from ...types import Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'SECOND', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'SECOND', 'maxInPeriod': 100}, 'perIpOauth2Override': {'period': 'SECOND', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.analytics:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Analytics'}
"""


from ...models.get_insight_response import GetInsightResponse
from ...models.universe_analytics_insights_api_status import UniverseAnalyticsInsightsApiStatus


def _get_kwargs(
    universe_id: int,
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/universe-analytics-insights/v2/universes/{universe_id}/insights/{id}/detail".format(
            universe_id=quote(str(universe_id), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetInsightResponse | UniverseAnalyticsInsightsApiStatus:
    if response.status_code == 200:
        response_200 = GetInsightResponse.from_dict(response.json())

        return response_200

    response_default = UniverseAnalyticsInsightsApiStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetInsightResponse | UniverseAnalyticsInsightsApiStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[GetInsightResponse | UniverseAnalyticsInsightsApiStatus]:
    """Returns detailed data for one insight.

     Validates universe read access, loads the insight, and returns a decorated payload when insights are
    enabled.

    Args:
        universe_id (int):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetInsightResponse | UniverseAnalyticsInsightsApiStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    id: str,
    *,
    client: AuthenticatedClient,
) -> GetInsightResponse | UniverseAnalyticsInsightsApiStatus | None:
    """Returns detailed data for one insight.

     Validates universe read access, loads the insight, and returns a decorated payload when insights are
    enabled.

    Args:
        universe_id (int):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetInsightResponse | UniverseAnalyticsInsightsApiStatus
    """

    return sync_detailed(
        universe_id=universe_id,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    id: str,
    *,
    client: AuthenticatedClient,
) -> Response[GetInsightResponse | UniverseAnalyticsInsightsApiStatus]:
    """Returns detailed data for one insight.

     Validates universe read access, loads the insight, and returns a decorated payload when insights are
    enabled.

    Args:
        universe_id (int):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetInsightResponse | UniverseAnalyticsInsightsApiStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    id: str,
    *,
    client: AuthenticatedClient,
) -> GetInsightResponse | UniverseAnalyticsInsightsApiStatus | None:
    """Returns detailed data for one insight.

     Validates universe read access, loads the insight, and returns a decorated payload when insights are
    enabled.

    Args:
        universe_id (int):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetInsightResponse | UniverseAnalyticsInsightsApiStatus
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            id=id,
            client=client,
        )
    ).parsed
