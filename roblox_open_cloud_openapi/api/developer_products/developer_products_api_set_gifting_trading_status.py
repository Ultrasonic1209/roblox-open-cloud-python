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
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.managed-pricing:write', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Developer products'}
"""


from ...models.error_response import ErrorResponse
from ...models.set_gifting_trading_status_request import SetGiftingTradingStatusRequest
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    body: SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/developer-products/v1/universes/{universe_id}/gifting-trading".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    if isinstance(body, SetGiftingTradingStatusRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, SetGiftingTradingStatusRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, SetGiftingTradingStatusRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | ErrorResponse | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | ErrorResponse]:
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
    body: SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | Unset = UNSET,
) -> Response[Any | ErrorResponse]:
    """Set gifting/trading status for a universe.

    Args:
        universe_id (int):
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | Unset = UNSET,
) -> Any | ErrorResponse | None:
    """Set gifting/trading status for a universe.

    Args:
        universe_id (int):
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | Unset = UNSET,
) -> Response[Any | ErrorResponse]:
    """Set gifting/trading status for a universe.

    Args:
        universe_id (int):
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | SetGiftingTradingStatusRequest
    | Unset = UNSET,
) -> Any | ErrorResponse | None:
    """Set gifting/trading status for a universe.

    Args:
        universe_id (int):
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.
        body (SetGiftingTradingStatusRequest | Unset): Request to set the gifting/trading status
            of a universe.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            body=body,
        )
    ).parsed
