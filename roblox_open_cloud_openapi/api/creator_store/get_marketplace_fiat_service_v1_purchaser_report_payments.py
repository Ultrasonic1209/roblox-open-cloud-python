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


from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'creator-store.purchase:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Creator Store'}
"""


import datetime
from io import BytesIO

from ...models.marketplace_fiat_service_models_price_filter import MarketplaceFiatServiceModelsPriceFilter
from ...types import File, Unset


def _get_kwargs(
    *,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    purchase_price_filter: MarketplaceFiatServiceModelsPriceFilter | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_start_date: str | Unset = UNSET
    if not isinstance(start_date, Unset):
        json_start_date = start_date.isoformat()
    params["startDate"] = json_start_date

    json_end_date: str | Unset = UNSET
    if not isinstance(end_date, Unset):
        json_end_date = end_date.isoformat()
    params["endDate"] = json_end_date

    json_purchase_price_filter: str | Unset = UNSET
    if not isinstance(purchase_price_filter, Unset):
        json_purchase_price_filter = purchase_price_filter.value

    params["purchasePriceFilter"] = json_purchase_price_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/marketplace-fiat-service/v1/purchaser/report/payments",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> File | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.text))

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    purchase_price_filter: MarketplaceFiatServiceModelsPriceFilter | Unset = UNSET,
) -> Response[File]:
    """
    Args:
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        purchase_price_filter (MarketplaceFiatServiceModelsPriceFilter | Unset): Represents which
            purchase price bucket to filter by in reports.
            Only used in the report download endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        start_date=start_date,
        end_date=end_date,
        purchase_price_filter=purchase_price_filter,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    purchase_price_filter: MarketplaceFiatServiceModelsPriceFilter | Unset = UNSET,
) -> File | None:
    """
    Args:
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        purchase_price_filter (MarketplaceFiatServiceModelsPriceFilter | Unset): Represents which
            purchase price bucket to filter by in reports.
            Only used in the report download endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return sync_detailed(
        client=client,
        start_date=start_date,
        end_date=end_date,
        purchase_price_filter=purchase_price_filter,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    purchase_price_filter: MarketplaceFiatServiceModelsPriceFilter | Unset = UNSET,
) -> Response[File]:
    """
    Args:
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        purchase_price_filter (MarketplaceFiatServiceModelsPriceFilter | Unset): Represents which
            purchase price bucket to filter by in reports.
            Only used in the report download endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        start_date=start_date,
        end_date=end_date,
        purchase_price_filter=purchase_price_filter,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    start_date: datetime.datetime | Unset = UNSET,
    end_date: datetime.datetime | Unset = UNSET,
    purchase_price_filter: MarketplaceFiatServiceModelsPriceFilter | Unset = UNSET,
) -> File | None:
    """
    Args:
        start_date (datetime.datetime | Unset):
        end_date (datetime.datetime | Unset):
        purchase_price_filter (MarketplaceFiatServiceModelsPriceFilter | Unset): Represents which
            purchase price bucket to filter by in reports.
            Only used in the report download endpoints.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return (
        await asyncio_detailed(
            client=client,
            start_date=start_date,
            end_date=end_date,
            purchase_price_filter=purchase_price_filter,
        )
    ).parsed
