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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe.analytics:read', 'targetResourceSpecifier': 'experiences'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.developer_subscriptions_api_error_response import DeveloperSubscriptionsApiErrorResponse
from ...models.developer_subscriptions_api_query_response import DeveloperSubscriptionsApiQueryResponse
from ...models.get_developer_subscriptions_analytics_request import GetDeveloperSubscriptionsAnalyticsRequest
from ...types import Unset


def _get_kwargs(
    experience_id: int,
    *,
    body: GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/experience-subscriptions/v1/experiences/{experience_id}/experience-subscriptions/analytics".format(
            experience_id=quote(str(experience_id), safe=""),
        ),
    }

    if isinstance(body, GetDeveloperSubscriptionsAnalyticsRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, GetDeveloperSubscriptionsAnalyticsRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, GetDeveloperSubscriptionsAnalyticsRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, GetDeveloperSubscriptionsAnalyticsRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse | None:
    if response.status_code == 200:
        response_200 = DeveloperSubscriptionsApiQueryResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeveloperSubscriptionsApiErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = DeveloperSubscriptionsApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = DeveloperSubscriptionsApiErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = DeveloperSubscriptionsApiErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = DeveloperSubscriptionsApiErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = DeveloperSubscriptionsApiErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    body: GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | Unset = UNSET,
) -> Response[DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse]:
    """Get the developer subscriptions analytics for a universe.

    Args:
        experience_id (int):
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    body: GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | Unset = UNSET,
) -> DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse | None:
    """Get the developer subscriptions analytics for a universe.

    Args:
        experience_id (int):
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse
    """

    return sync_detailed(
        experience_id=experience_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    body: GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | Unset = UNSET,
) -> Response[DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse]:
    """Get the developer subscriptions analytics for a universe.

    Args:
        experience_id (int):
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    body: GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | GetDeveloperSubscriptionsAnalyticsRequest
    | Unset = UNSET,
) -> DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse | None:
    """Get the developer subscriptions analytics for a universe.

    Args:
        experience_id (int):
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.
        body (GetDeveloperSubscriptionsAnalyticsRequest | Unset): Request model for
            GetDeveloperSubscriptionsAnalytics.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeveloperSubscriptionsApiErrorResponse | DeveloperSubscriptionsApiQueryResponse
    """

    return (
        await asyncio_detailed(
            experience_id=experience_id,
            client=client,
            body=body,
        )
    ).parsed
