from http import HTTPStatus
from typing import TYPE_CHECKING, Any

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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 240}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 240}}, 'x-roblox-scopes': [{'name': 'universe.fiat-paid-access:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


import datetime

from ...models.google_rpc_status import GoogleRpcStatus
from ...models.roblox_paid_access_fiat_paid_access_service_v1_get_purchases_by_product_response import (
    RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse,
)
from ...types import Unset


def _get_kwargs(
    *,
    root_place_id: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["rootPlaceId"] = root_place_id

    params["limit"] = limit

    params["fetchBackwardsFromCursor"] = fetch_backwards_from_cursor

    json_start_time: str | Unset = UNSET
    if not isinstance(start_time, Unset):
        json_start_time = start_time.isoformat()
    params["startTime"] = json_start_time

    json_end_time: str | Unset = UNSET
    if not isinstance(end_time, Unset):
        json_end_time = end_time.isoformat()
    params["endTime"] = json_end_time

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/fiat-paid-access-service/v1/purchase/list",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse:
    if response.status_code == 200:
        response_200 = RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse.from_dict(response.json())

        return response_200

    response_default = GoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    root_place_id: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse]:
    """
    Args:
        root_place_id (int | Unset):
        limit (int | Unset):
        fetch_backwards_from_cursor (bool | Unset):
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse]
    """

    kwargs = _get_kwargs(
        root_place_id=root_place_id,
        limit=limit,
        fetch_backwards_from_cursor=fetch_backwards_from_cursor,
        start_time=start_time,
        end_time=end_time,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    root_place_id: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse | None:
    """
    Args:
        root_place_id (int | Unset):
        limit (int | Unset):
        fetch_backwards_from_cursor (bool | Unset):
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse
    """

    return sync_detailed(
        client=client,
        root_place_id=root_place_id,
        limit=limit,
        fetch_backwards_from_cursor=fetch_backwards_from_cursor,
        start_time=start_time,
        end_time=end_time,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    root_place_id: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse]:
    """
    Args:
        root_place_id (int | Unset):
        limit (int | Unset):
        fetch_backwards_from_cursor (bool | Unset):
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse]
    """

    kwargs = _get_kwargs(
        root_place_id=root_place_id,
        limit=limit,
        fetch_backwards_from_cursor=fetch_backwards_from_cursor,
        start_time=start_time,
        end_time=end_time,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    root_place_id: int | Unset = UNSET,
    limit: int | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse | None:
    """
    Args:
        root_place_id (int | Unset):
        limit (int | Unset):
        fetch_backwards_from_cursor (bool | Unset):
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetPurchasesByProductResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            root_place_id=root_place_id,
            limit=limit,
            fetch_backwards_from_cursor=fetch_backwards_from_cursor,
            start_time=start_time,
            end_time=end_time,
            cursor=cursor,
        )
    ).parsed
