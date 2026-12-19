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


from ...models.google_rpc_status import GoogleRpcStatus
from ...models.roblox_paid_access_fiat_paid_access_service_v1_get_products_by_seller_response import (
    RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse,
)
from ...types import Unset


def _get_kwargs(
    *,
    limit: int | Unset = UNSET,
    group_id: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["groupId"] = group_id

    params["cursor"] = cursor

    params["fetchBackwardsFromCursor"] = fetch_backwards_from_cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/fiat-paid-access-service/v1/product/seller",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse:
    if response.status_code == 200:
        response_200 = RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse.from_dict(response.json())

        return response_200

    response_default = GoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    group_id: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse]:
    """
    Args:
        limit (int | Unset):
        group_id (int | Unset):
        cursor (str | Unset):
        fetch_backwards_from_cursor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse]
    """

    kwargs = _get_kwargs(
        limit=limit,
        group_id=group_id,
        cursor=cursor,
        fetch_backwards_from_cursor=fetch_backwards_from_cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    group_id: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse | None:
    """
    Args:
        limit (int | Unset):
        group_id (int | Unset):
        cursor (str | Unset):
        fetch_backwards_from_cursor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse
    """

    return sync_detailed(
        client=client,
        limit=limit,
        group_id=group_id,
        cursor=cursor,
        fetch_backwards_from_cursor=fetch_backwards_from_cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    group_id: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse]:
    """
    Args:
        limit (int | Unset):
        group_id (int | Unset):
        cursor (str | Unset):
        fetch_backwards_from_cursor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse]
    """

    kwargs = _get_kwargs(
        limit=limit,
        group_id=group_id,
        cursor=cursor,
        fetch_backwards_from_cursor=fetch_backwards_from_cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    group_id: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    fetch_backwards_from_cursor: bool | Unset = UNSET,
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse | None:
    """
    Args:
        limit (int | Unset):
        group_id (int | Unset):
        cursor (str | Unset):
        fetch_backwards_from_cursor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetProductsBySellerResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            group_id=group_id,
            cursor=cursor,
            fetch_backwards_from_cursor=fetch_backwards_from_cursor,
        )
    ).parsed
