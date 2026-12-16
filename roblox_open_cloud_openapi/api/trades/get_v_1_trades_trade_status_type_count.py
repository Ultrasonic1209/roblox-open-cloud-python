from http import HTTPStatus
from typing import TYPE_CHECKING, Any, cast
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
from ...types import Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Trades'}
"""


from ...models.get_v1_trades_trade_status_type_count_trade_status_type import (
    GetV1TradesTradeStatusTypeCountTradeStatusType,
)
from ...models.roblox_trades_api_trade_count_response import RobloxTradesApiTradeCountResponse


def _get_kwargs(
    trade_status_type: GetV1TradesTradeStatusTypeCountTradeStatusType,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://trades.roblox.com/v1/trades/{trade_status_type}/count".format(
            trade_status_type=quote(str(trade_status_type), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxTradesApiTradeCountResponse | None:
    if response.status_code == 200:
        response_200 = RobloxTradesApiTradeCountResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxTradesApiTradeCountResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    trade_status_type: GetV1TradesTradeStatusTypeCountTradeStatusType,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxTradesApiTradeCountResponse]:
    """Gets the total number of pending trades for the authenticated user.
    Inbound is the only accepted tradeStatusType.

    Args:
        trade_status_type (GetV1TradesTradeStatusTypeCountTradeStatusType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxTradesApiTradeCountResponse]
    """

    kwargs = _get_kwargs(
        trade_status_type=trade_status_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trade_status_type: GetV1TradesTradeStatusTypeCountTradeStatusType,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxTradesApiTradeCountResponse | None:
    """Gets the total number of pending trades for the authenticated user.
    Inbound is the only accepted tradeStatusType.

    Args:
        trade_status_type (GetV1TradesTradeStatusTypeCountTradeStatusType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxTradesApiTradeCountResponse
    """

    return sync_detailed(
        trade_status_type=trade_status_type,
        client=client,
    ).parsed


async def asyncio_detailed(
    trade_status_type: GetV1TradesTradeStatusTypeCountTradeStatusType,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxTradesApiTradeCountResponse]:
    """Gets the total number of pending trades for the authenticated user.
    Inbound is the only accepted tradeStatusType.

    Args:
        trade_status_type (GetV1TradesTradeStatusTypeCountTradeStatusType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxTradesApiTradeCountResponse]
    """

    kwargs = _get_kwargs(
        trade_status_type=trade_status_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trade_status_type: GetV1TradesTradeStatusTypeCountTradeStatusType,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxTradesApiTradeCountResponse | None:
    """Gets the total number of pending trades for the authenticated user.
    Inbound is the only accepted tradeStatusType.

    Args:
        trade_status_type (GetV1TradesTradeStatusTypeCountTradeStatusType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxTradesApiTradeCountResponse
    """

    return (
        await asyncio_detailed(
            trade_status_type=trade_status_type,
            client=client,
        )
    ).parsed
