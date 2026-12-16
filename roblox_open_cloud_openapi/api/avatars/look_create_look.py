from http import HTTPStatus
from typing import TYPE_CHECKING, Any, cast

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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 10}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 50}}, 'x-roblox-scopes': [{'name': 'marketplace.look:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars'}
"""


from ...models.create_look_request import CreateLookRequest
from ...models.create_look_response import CreateLookResponse
from ...types import Unset


def _get_kwargs(
    *,
    body: CreateLookRequest | CreateLookRequest | CreateLookRequest | CreateLookRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/look-api/v1/looks/create",
    }

    if isinstance(body, CreateLookRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CreateLookRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateLookRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CreateLookRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CreateLookResponse | None:
    if response.status_code == 200:
        response_200 = CreateLookResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | CreateLookResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateLookRequest | CreateLookRequest | CreateLookRequest | CreateLookRequest | Unset = UNSET,
) -> Response[Any | CreateLookResponse]:
    """Creates an avatar or makeup look.

    Args:
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateLookResponse]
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
    body: CreateLookRequest | CreateLookRequest | CreateLookRequest | CreateLookRequest | Unset = UNSET,
) -> Any | CreateLookResponse | None:
    """Creates an avatar or makeup look.

    Args:
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateLookResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateLookRequest | CreateLookRequest | CreateLookRequest | CreateLookRequest | Unset = UNSET,
) -> Response[Any | CreateLookResponse]:
    """Creates an avatar or makeup look.

    Args:
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreateLookResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateLookRequest | CreateLookRequest | CreateLookRequest | CreateLookRequest | Unset = UNSET,
) -> Any | CreateLookResponse | None:
    """Creates an avatar or makeup look.

    Args:
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.
        body (CreateLookRequest | Unset): Request model for creating an avatar or makeup look.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreateLookResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
