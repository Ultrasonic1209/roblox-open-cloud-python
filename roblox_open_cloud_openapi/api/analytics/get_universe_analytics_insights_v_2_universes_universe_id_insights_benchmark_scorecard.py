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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 900}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 900}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 3000}, 'perIpOauth2Override': {'period': 'MINUTE', 'maxInPeriod': 3000}}, 'x-roblox-scopes': [{'name': 'universe.analytics:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Analytics'}
"""


from ...models.get_benchmark_scorecard_response import GetBenchmarkScorecardResponse
from ...models.universe_analytics_insights_api_status import UniverseAnalyticsInsightsApiStatus
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    metric: str | Unset = UNSET,
    benchmark_time: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["metric"] = metric

    params["benchmarkTime"] = benchmark_time

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/universe-analytics-insights/v2/universes/{universe_id}/insights/benchmark-scorecard".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus:
    if response.status_code == 200:
        response_200 = GetBenchmarkScorecardResponse.from_dict(response.json())

        return response_200

    response_default = UniverseAnalyticsInsightsApiStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus]:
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
    metric: str | Unset = UNSET,
    benchmark_time: str | Unset = UNSET,
) -> Response[GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus]:
    """Returns the benchmark scorecard for a given metric.

    Args:
        universe_id (int):
        metric (str | Unset):
        benchmark_time (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        metric=metric,
        benchmark_time=benchmark_time,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    metric: str | Unset = UNSET,
    benchmark_time: str | Unset = UNSET,
) -> GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus | None:
    """Returns the benchmark scorecard for a given metric.

    Args:
        universe_id (int):
        metric (str | Unset):
        benchmark_time (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        metric=metric,
        benchmark_time=benchmark_time,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    metric: str | Unset = UNSET,
    benchmark_time: str | Unset = UNSET,
) -> Response[GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus]:
    """Returns the benchmark scorecard for a given metric.

    Args:
        universe_id (int):
        metric (str | Unset):
        benchmark_time (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        metric=metric,
        benchmark_time=benchmark_time,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    metric: str | Unset = UNSET,
    benchmark_time: str | Unset = UNSET,
) -> GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus | None:
    """Returns the benchmark scorecard for a given metric.

    Args:
        universe_id (int):
        metric (str | Unset):
        benchmark_time (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetBenchmarkScorecardResponse | UniverseAnalyticsInsightsApiStatus
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            metric=metric,
            benchmark_time=benchmark_time,
        )
    ).parsed
