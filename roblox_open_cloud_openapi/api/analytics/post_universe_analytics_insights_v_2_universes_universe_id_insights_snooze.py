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
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'SECOND', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'SECOND', 'maxInPeriod': 100}, 'perIpOauth2Override': {'period': 'SECOND', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.analytics:write', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Analytics'}
"""


from ...models.insight_type import InsightType
from ...models.snooze_insight_response import SnoozeInsightResponse
from ...models.universe_analytics_insights_api_status import UniverseAnalyticsInsightsApiStatus
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    insight_type: InsightType | Unset = UNSET,
    snooze_key: str | Unset = UNSET,
    snooze_duration: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_insight_type: str | Unset = UNSET
    if not isinstance(insight_type, Unset):
        json_insight_type = insight_type.value

    params["insightType"] = json_insight_type

    params["snoozeKey"] = snooze_key

    params["snoozeDuration"] = snooze_duration

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/universe-analytics-insights/v2/universes/{universe_id}/insights/snooze".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus:
    if response.status_code == 200:
        response_200 = SnoozeInsightResponse.from_dict(response.json())

        return response_200

    response_default = UniverseAnalyticsInsightsApiStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus]:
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
    insight_type: InsightType | Unset = UNSET,
    snooze_key: str | Unset = UNSET,
    snooze_duration: str | Unset = UNSET,
) -> Response[SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus]:
    """Snoozes an insight by the snooze key and insight type.

    Args:
        universe_id (int):
        insight_type (InsightType | Unset): Represents the different types of insights.
        snooze_key (str | Unset):
        snooze_duration (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        insight_type=insight_type,
        snooze_key=snooze_key,
        snooze_duration=snooze_duration,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    insight_type: InsightType | Unset = UNSET,
    snooze_key: str | Unset = UNSET,
    snooze_duration: str | Unset = UNSET,
) -> SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus | None:
    """Snoozes an insight by the snooze key and insight type.

    Args:
        universe_id (int):
        insight_type (InsightType | Unset): Represents the different types of insights.
        snooze_key (str | Unset):
        snooze_duration (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        insight_type=insight_type,
        snooze_key=snooze_key,
        snooze_duration=snooze_duration,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    insight_type: InsightType | Unset = UNSET,
    snooze_key: str | Unset = UNSET,
    snooze_duration: str | Unset = UNSET,
) -> Response[SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus]:
    """Snoozes an insight by the snooze key and insight type.

    Args:
        universe_id (int):
        insight_type (InsightType | Unset): Represents the different types of insights.
        snooze_key (str | Unset):
        snooze_duration (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        insight_type=insight_type,
        snooze_key=snooze_key,
        snooze_duration=snooze_duration,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    insight_type: InsightType | Unset = UNSET,
    snooze_key: str | Unset = UNSET,
    snooze_duration: str | Unset = UNSET,
) -> SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus | None:
    """Snoozes an insight by the snooze key and insight type.

    Args:
        universe_id (int):
        insight_type (InsightType | Unset): Represents the different types of insights.
        snooze_key (str | Unset):
        snooze_duration (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SnoozeInsightResponse | UniverseAnalyticsInsightsApiStatus
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            insight_type=insight_type,
            snooze_key=snooze_key,
            snooze_duration=snooze_duration,
        )
    ).parsed
