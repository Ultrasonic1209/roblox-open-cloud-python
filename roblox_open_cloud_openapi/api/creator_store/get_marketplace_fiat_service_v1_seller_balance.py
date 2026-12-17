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
from ...types import Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'creator-store.payout:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Creator Store'}
"""


from ...models.google_rpc_status import GoogleRpcStatus
from ...models.roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_account_balance_response import (
    RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse,
)


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/marketplace-fiat-service/v1/seller/balance",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse:
    if response.status_code == 200:
        response_200 = (
            RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse.from_dict(
                response.json()
            )
        )

        return response_200

    response_default = GoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse
]:
    """
    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse | None:
    """
    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[
    GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse
]:
    """
    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse | None:
    """
    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerAccountBalanceResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
