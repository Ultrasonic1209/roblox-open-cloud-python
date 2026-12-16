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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 6000}}, 'x-roblox-scopes': [{'name': 'marketplace.favorite:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars'}
"""


from ...models.look_favorite_request import LookFavoriteRequest
from ...models.look_favorite_response import LookFavoriteResponse
from ...types import Unset


def _get_kwargs(
    *,
    body: LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/look-api/v1/looks/favorite/delete",
    }

    if isinstance(body, LookFavoriteRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, LookFavoriteRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, LookFavoriteRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, LookFavoriteRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | LookFavoriteResponse | None:
    if response.status_code == 200:
        response_200 = LookFavoriteResponse.from_dict(response.json())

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
) -> Response[Any | LookFavoriteResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | Unset = UNSET,
) -> Response[Any | LookFavoriteResponse]:
    """Removes a look from the signed-in user's favorites.

    Args:
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LookFavoriteResponse]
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
    body: LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | Unset = UNSET,
) -> Any | LookFavoriteResponse | None:
    """Removes a look from the signed-in user's favorites.

    Args:
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LookFavoriteResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | Unset = UNSET,
) -> Response[Any | LookFavoriteResponse]:
    """Removes a look from the signed-in user's favorites.

    Args:
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LookFavoriteResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | LookFavoriteRequest | Unset = UNSET,
) -> Any | LookFavoriteResponse | None:
    """Removes a look from the signed-in user's favorites.

    Args:
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look
        body (LookFavoriteRequest | Unset): Request model for favoriting/unfavoriting a look

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LookFavoriteResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
