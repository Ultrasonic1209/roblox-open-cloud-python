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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'universe.fiat-paid-access:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.google_rpc_status import GoogleRpcStatus
from ...models.roblox_paid_access_fiat_paid_access_service_v1_get_fiat_payout_account_status_response import (
    RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse,
)


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/fiat-paid-access-service/v1/payout/account-status",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse:
    if response.status_code == 200:
        response_200 = RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse.from_dict(
            response.json()
        )

        return response_200

    response_default = GoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse]:
    """
    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse | None:
    """
    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse]:
    """
    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse | None:
    """
    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GoogleRpcStatus | RobloxPaidAccessFiatPaidAccessServiceV1GetFiatPayoutAccountStatusResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
