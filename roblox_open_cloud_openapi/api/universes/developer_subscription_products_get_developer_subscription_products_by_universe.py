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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.subscription-product:read', 'targetResourceSpecifier': 'experiences', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.developer_subscriptions_api_error_response import DeveloperSubscriptionsApiErrorResponse
from ...models.get_developer_subscription_products_by_universe_response import (
    GetDeveloperSubscriptionProductsByUniverseResponse,
)
from ...types import Unset


def _get_kwargs(
    experience_id: int,
    *,
    cursor: str | Unset = UNSET,
    results_per_page: int | Unset = 10,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["Cursor"] = cursor

    params["ResultsPerPage"] = results_per_page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/experience-subscriptions/v1/experiences/{experience_id}/experience-subscriptions".format(
            experience_id=quote(str(experience_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse | None:
    if response.status_code == 200:
        response_200 = GetDeveloperSubscriptionProductsByUniverseResponse.from_dict(response.json())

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
) -> Response[DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse]:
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
    cursor: str | Unset = UNSET,
    results_per_page: int | Unset = 10,
) -> Response[DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse]:
    """Get developer subscription products for a universe.

    Args:
        experience_id (int):
        cursor (str | Unset):
        results_per_page (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        cursor=cursor,
        results_per_page=results_per_page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    results_per_page: int | Unset = 10,
) -> DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse | None:
    """Get developer subscription products for a universe.

    Args:
        experience_id (int):
        cursor (str | Unset):
        results_per_page (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse
    """

    return sync_detailed(
        experience_id=experience_id,
        client=client,
        cursor=cursor,
        results_per_page=results_per_page,
    ).parsed


async def asyncio_detailed(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    results_per_page: int | Unset = 10,
) -> Response[DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse]:
    """Get developer subscription products for a universe.

    Args:
        experience_id (int):
        cursor (str | Unset):
        results_per_page (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        cursor=cursor,
        results_per_page=results_per_page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    cursor: str | Unset = UNSET,
    results_per_page: int | Unset = 10,
) -> DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse | None:
    """Get developer subscription products for a universe.

    Args:
        experience_id (int):
        cursor (str | Unset):
        results_per_page (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeveloperSubscriptionsApiErrorResponse | GetDeveloperSubscriptionProductsByUniverseResponse
    """

    return (
        await asyncio_detailed(
            experience_id=experience_id,
            client=client,
            cursor=cursor,
            results_per_page=results_per_page,
        )
    ).parsed
