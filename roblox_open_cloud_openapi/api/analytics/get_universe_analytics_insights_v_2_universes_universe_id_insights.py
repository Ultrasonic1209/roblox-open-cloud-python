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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'SECOND', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'SECOND', 'maxInPeriod': 100}, 'perIpOauth2Override': {'period': 'SECOND', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.analytics:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Analytics'}
"""


from ...models.get_insights_response import GetInsightsResponse
from ...models.insight_type import InsightType
from ...models.universe_analytics_insights_api_status import UniverseAnalyticsInsightsApiStatus
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    cursor: str | Unset = UNSET,
    insight_types: list[InsightType] | Unset = UNSET,
    created_before_utc_time: str | Unset = UNSET,
    variants: list[str] | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cursor"] = cursor

    json_insight_types: list[str] | Unset = UNSET
    if not isinstance(insight_types, Unset):
        json_insight_types = []
        for insight_types_item_data in insight_types:
            insight_types_item = insight_types_item_data.value
            json_insight_types.append(insight_types_item)

    params["insightTypes"] = json_insight_types

    params["createdBeforeUtcTime"] = created_before_utc_time

    json_variants: list[str] | Unset = UNSET
    if not isinstance(variants, Unset):
        json_variants = variants

    params["variants"] = json_variants

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/universe-analytics-insights/v2/universes/{universe_id}/insights".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetInsightsResponse | UniverseAnalyticsInsightsApiStatus:
    if response.status_code == 200:
        response_200 = GetInsightsResponse.from_dict(response.json())

        return response_200

    response_default = UniverseAnalyticsInsightsApiStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetInsightsResponse | UniverseAnalyticsInsightsApiStatus]:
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
    cursor: str | Unset = UNSET,
    insight_types: list[InsightType] | Unset = UNSET,
    created_before_utc_time: str | Unset = UNSET,
    variants: list[str] | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[GetInsightsResponse | UniverseAnalyticsInsightsApiStatus]:
    """Returns a paginated list of insights.

    Args:
        universe_id (int):
        cursor (str | Unset):
        insight_types (list[InsightType] | Unset):
        created_before_utc_time (str | Unset):
        variants (list[str] | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetInsightsResponse | UniverseAnalyticsInsightsApiStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        cursor=cursor,
        insight_types=insight_types,
        created_before_utc_time=created_before_utc_time,
        variants=variants,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    insight_types: list[InsightType] | Unset = UNSET,
    created_before_utc_time: str | Unset = UNSET,
    variants: list[str] | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> GetInsightsResponse | UniverseAnalyticsInsightsApiStatus | None:
    """Returns a paginated list of insights.

    Args:
        universe_id (int):
        cursor (str | Unset):
        insight_types (list[InsightType] | Unset):
        created_before_utc_time (str | Unset):
        variants (list[str] | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetInsightsResponse | UniverseAnalyticsInsightsApiStatus
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        cursor=cursor,
        insight_types=insight_types,
        created_before_utc_time=created_before_utc_time,
        variants=variants,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    insight_types: list[InsightType] | Unset = UNSET,
    created_before_utc_time: str | Unset = UNSET,
    variants: list[str] | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[GetInsightsResponse | UniverseAnalyticsInsightsApiStatus]:
    """Returns a paginated list of insights.

    Args:
        universe_id (int):
        cursor (str | Unset):
        insight_types (list[InsightType] | Unset):
        created_before_utc_time (str | Unset):
        variants (list[str] | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetInsightsResponse | UniverseAnalyticsInsightsApiStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        cursor=cursor,
        insight_types=insight_types,
        created_before_utc_time=created_before_utc_time,
        variants=variants,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    insight_types: list[InsightType] | Unset = UNSET,
    created_before_utc_time: str | Unset = UNSET,
    variants: list[str] | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> GetInsightsResponse | UniverseAnalyticsInsightsApiStatus | None:
    """Returns a paginated list of insights.

    Args:
        universe_id (int):
        cursor (str | Unset):
        insight_types (list[InsightType] | Unset):
        created_before_utc_time (str | Unset):
        variants (list[str] | Unset):
        limit (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetInsightsResponse | UniverseAnalyticsInsightsApiStatus
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            cursor=cursor,
            insight_types=insight_types,
            created_before_utc_time=created_before_utc_time,
            variants=variants,
            limit=limit,
        )
    ).parsed
