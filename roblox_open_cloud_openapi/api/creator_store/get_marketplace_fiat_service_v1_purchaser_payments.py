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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'creator-store.purchase:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Creator Store'}
"""


import datetime

from ...models.google_rpc_status import GoogleRpcStatus
from ...models.roblox_marketplace_fiat_marketplace_fiat_account_service_v1_beta_1_get_purchaser_payments_response import (
    RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse,
)
from ...models.roblox_marketplace_fiat_shared_v1_beta_1_purchase_price_filter import (
    RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter,
)
from ...types import Unset


def _get_kwargs(
    *,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,
    purchase_price_filter: RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["pageInfo.cursor"] = page_info_cursor

    params["pageInfo.pageSize"] = page_info_page_size

    params["pageInfo.previous"] = page_info_previous

    json_start_date_time: str | Unset = UNSET
    if not isinstance(start_date_time, Unset):
        json_start_date_time = start_date_time.isoformat()
    params["startDateTime"] = json_start_date_time

    json_end_date_time: str | Unset = UNSET
    if not isinstance(end_date_time, Unset):
        json_end_date_time = end_date_time.isoformat()
    params["endDateTime"] = json_end_date_time

    json_purchase_price_filter: str | Unset = UNSET
    if not isinstance(purchase_price_filter, Unset):
        json_purchase_price_filter = purchase_price_filter.value

    params["purchasePriceFilter"] = json_purchase_price_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/marketplace-fiat-service/v1/purchaser/payments",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse:
    if response.status_code == 200:
        response_200 = RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse.from_dict(
            response.json()
        )

        return response_200

    response_default = GoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,
    purchase_price_filter: RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset = UNSET,
) -> Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse]:
    """
    Args:
        page_info_cursor (str | Unset):
        page_info_page_size (int | Unset):
        page_info_previous (bool | Unset):
        start_date_time (datetime.datetime | Unset):
        end_date_time (datetime.datetime | Unset):
        purchase_price_filter (RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse]
    """

    kwargs = _get_kwargs(
        page_info_cursor=page_info_cursor,
        page_info_page_size=page_info_page_size,
        page_info_previous=page_info_previous,
        start_date_time=start_date_time,
        end_date_time=end_date_time,
        purchase_price_filter=purchase_price_filter,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,
    purchase_price_filter: RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset = UNSET,
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse | None:
    """
    Args:
        page_info_cursor (str | Unset):
        page_info_page_size (int | Unset):
        page_info_previous (bool | Unset):
        start_date_time (datetime.datetime | Unset):
        end_date_time (datetime.datetime | Unset):
        purchase_price_filter (RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse
    """

    return sync_detailed(
        client=client,
        page_info_cursor=page_info_cursor,
        page_info_page_size=page_info_page_size,
        page_info_previous=page_info_previous,
        start_date_time=start_date_time,
        end_date_time=end_date_time,
        purchase_price_filter=purchase_price_filter,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,
    purchase_price_filter: RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset = UNSET,
) -> Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse]:
    """
    Args:
        page_info_cursor (str | Unset):
        page_info_page_size (int | Unset):
        page_info_previous (bool | Unset):
        start_date_time (datetime.datetime | Unset):
        end_date_time (datetime.datetime | Unset):
        purchase_price_filter (RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse]
    """

    kwargs = _get_kwargs(
        page_info_cursor=page_info_cursor,
        page_info_page_size=page_info_page_size,
        page_info_previous=page_info_previous,
        start_date_time=start_date_time,
        end_date_time=end_date_time,
        purchase_price_filter=purchase_price_filter,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    page_info_cursor: str | Unset = UNSET,
    page_info_page_size: int | Unset = UNSET,
    page_info_previous: bool | Unset = UNSET,
    start_date_time: datetime.datetime | Unset = UNSET,
    end_date_time: datetime.datetime | Unset = UNSET,
    purchase_price_filter: RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset = UNSET,
) -> GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse | None:
    """
    Args:
        page_info_cursor (str | Unset):
        page_info_page_size (int | Unset):
        page_info_previous (bool | Unset):
        start_date_time (datetime.datetime | Unset):
        end_date_time (datetime.datetime | Unset):
        purchase_price_filter (RobloxMarketplaceFiatSharedV1Beta1PurchasePriceFilter | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxMarketplaceFiatMarketplaceFiatAccountServiceV1Beta1GetPurchaserPaymentsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            page_info_cursor=page_info_cursor,
            page_info_page_size=page_info_page_size,
            page_info_previous=page_info_previous,
            start_date_time=start_date_time,
            end_date_time=end_date_time,
            purchase_price_filter=purchase_price_filter,
        )
    ).parsed
