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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'creator-store-product:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Creator Store'}
"""


from ...models.google_rpc_status import GoogleRpcStatus
from ...models.roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_seller_fiat_products_response import (
    RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse,
)
from ...models.roblox_marketplace_fiat_shared_v1_beta_1_product_type import (
    RobloxMarketplaceFiatSharedV1Beta1ProductType,
)
from ...types import Unset


def _get_kwargs(
    product_type: RobloxMarketplaceFiatSharedV1Beta1ProductType,
    *,
    is_free: bool | Unset = UNSET,
    is_purchasable_per_seller: bool | Unset = UNSET,
    include_pricing: bool | Unset = UNSET,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["isFree"] = is_free

    params["isPurchasablePerSeller"] = is_purchasable_per_seller

    params["includePricing"] = include_pricing

    params["pageInfo.cursor"] = page_info_cursor

    params["pageInfo.pageSize"] = page_info_page_size

    params["pageInfo.previous"] = page_info_previous

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/marketplace-fiat-service/v1/seller/products/{product_type}".format(
            product_type=quote(str(product_type), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse:
    if response.status_code == 200:
        response_200 = RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse.from_dict(
            response.json()
        )

        return response_200

    response_default = GoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    product_type: RobloxMarketplaceFiatSharedV1Beta1ProductType,
    *,
    client: AuthenticatedClient,
    is_free: bool | Unset = UNSET,
    is_purchasable_per_seller: bool | Unset = UNSET,
    include_pricing: bool | Unset = UNSET,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
) -> Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse]:
    """
    Args:
        product_type (RobloxMarketplaceFiatSharedV1Beta1ProductType):
        is_free (bool | Unset):
        is_purchasable_per_seller (bool | Unset):
        include_pricing (bool | Unset):
        page_info_cursor (str | Unset):
        page_info_page_size (int | Unset):
        page_info_previous (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse]
    """

    kwargs = _get_kwargs(
        product_type=product_type,
        is_free=is_free,
        is_purchasable_per_seller=is_purchasable_per_seller,
        include_pricing=include_pricing,
        page_info_cursor=page_info_cursor,
        page_info_page_size=page_info_page_size,
        page_info_previous=page_info_previous,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    product_type: RobloxMarketplaceFiatSharedV1Beta1ProductType,
    *,
    client: AuthenticatedClient,
    is_free: bool | Unset = UNSET,
    is_purchasable_per_seller: bool | Unset = UNSET,
    include_pricing: bool | Unset = UNSET,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse | None:
    """
    Args:
        product_type (RobloxMarketplaceFiatSharedV1Beta1ProductType):
        is_free (bool | Unset):
        is_purchasable_per_seller (bool | Unset):
        include_pricing (bool | Unset):
        page_info_cursor (str | Unset):
        page_info_page_size (int | Unset):
        page_info_previous (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse
    """

    return sync_detailed(
        product_type=product_type,
        client=client,
        is_free=is_free,
        is_purchasable_per_seller=is_purchasable_per_seller,
        include_pricing=include_pricing,
        page_info_cursor=page_info_cursor,
        page_info_page_size=page_info_page_size,
        page_info_previous=page_info_previous,
    ).parsed


async def asyncio_detailed(
    product_type: RobloxMarketplaceFiatSharedV1Beta1ProductType,
    *,
    client: AuthenticatedClient,
    is_free: bool | Unset = UNSET,
    is_purchasable_per_seller: bool | Unset = UNSET,
    include_pricing: bool | Unset = UNSET,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
) -> Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse]:
    """
    Args:
        product_type (RobloxMarketplaceFiatSharedV1Beta1ProductType):
        is_free (bool | Unset):
        is_purchasable_per_seller (bool | Unset):
        include_pricing (bool | Unset):
        page_info_cursor (str | Unset):
        page_info_page_size (int | Unset):
        page_info_previous (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse]
    """

    kwargs = _get_kwargs(
        product_type=product_type,
        is_free=is_free,
        is_purchasable_per_seller=is_purchasable_per_seller,
        include_pricing=include_pricing,
        page_info_cursor=page_info_cursor,
        page_info_page_size=page_info_page_size,
        page_info_previous=page_info_previous,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    product_type: RobloxMarketplaceFiatSharedV1Beta1ProductType,
    *,
    client: AuthenticatedClient,
    is_free: bool | Unset = UNSET,
    is_purchasable_per_seller: bool | Unset = UNSET,
    include_pricing: bool | Unset = UNSET,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse | None:
    """
    Args:
        product_type (RobloxMarketplaceFiatSharedV1Beta1ProductType):
        is_free (bool | Unset):
        is_purchasable_per_seller (bool | Unset):
        include_pricing (bool | Unset):
        page_info_cursor (str | Unset):
        page_info_page_size (int | Unset):
        page_info_previous (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetSellerFiatProductsResponse
    """

    return (
        await asyncio_detailed(
            product_type=product_type,
            client=client,
            is_free=is_free,
            is_purchasable_per_seller=is_purchasable_per_seller,
            include_pricing=include_pricing,
            page_info_cursor=page_info_cursor,
            page_info_page_size=page_info_page_size,
            page_info_previous=page_info_previous,
        )
    ).parsed
