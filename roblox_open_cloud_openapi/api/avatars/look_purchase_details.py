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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 50}}, 'x-roblox-scopes': [{'name': 'marketplace.look:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars'}
"""


from ...models.purchase_details_request import PurchaseDetailsRequest
from ...types import Unset


def _get_kwargs(
    *,
    body: PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/look-api/v1/looks/purchase-details",
    }

    if isinstance(body, PurchaseDetailsRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, PurchaseDetailsRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PurchaseDetailsRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, PurchaseDetailsRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PurchaseDetailsRequest | None:
    if response.status_code == 200:
        response_200 = PurchaseDetailsRequest.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PurchaseDetailsRequest]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | Unset = UNSET,
) -> Response[PurchaseDetailsRequest]:
    """Gets the items and price for buying a set of avatar items as a look.

    Args:
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PurchaseDetailsRequest]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | Unset = UNSET,
) -> PurchaseDetailsRequest | None:
    """Gets the items and price for buying a set of avatar items as a look.

    Args:
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PurchaseDetailsRequest
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | Unset = UNSET,
) -> Response[PurchaseDetailsRequest]:
    """Gets the items and price for buying a set of avatar items as a look.

    Args:
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PurchaseDetailsRequest]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | PurchaseDetailsRequest
    | Unset = UNSET,
) -> PurchaseDetailsRequest | None:
    """Gets the items and price for buying a set of avatar items as a look.

    Args:
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint
        body (PurchaseDetailsRequest | Unset): Request model for preview avatar endpoint

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PurchaseDetailsRequest
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
