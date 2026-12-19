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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 120}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 120}}, 'x-roblox-scopes': [{'name': 'universe.shop:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.list_shops_by_scope_response import ListShopsByScopeResponse
from ...models.scope_type import ScopeType


def _get_kwargs(
    *,
    scope_type: ScopeType,
    scope_scope_id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_scope_type = scope_type.value
    params["scope.type"] = json_scope_type

    params["scope.scopeId"] = scope_scope_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops-api/v1/shops",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListShopsByScopeResponse | None:
    if response.status_code == 200:
        response_200 = ListShopsByScopeResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListShopsByScopeResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    scope_type: ScopeType,
    scope_scope_id: str,
) -> Response[ListShopsByScopeResponse]:
    """Returns a list of shops for the given scope.

    Args:
        scope_type (ScopeType): The type of scope that identifies a shop.
        scope_scope_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListShopsByScopeResponse]
    """

    kwargs = _get_kwargs(
        scope_type=scope_type,
        scope_scope_id=scope_scope_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    scope_type: ScopeType,
    scope_scope_id: str,
) -> ListShopsByScopeResponse | None:
    """Returns a list of shops for the given scope.

    Args:
        scope_type (ScopeType): The type of scope that identifies a shop.
        scope_scope_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListShopsByScopeResponse
    """

    return sync_detailed(
        client=client,
        scope_type=scope_type,
        scope_scope_id=scope_scope_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    scope_type: ScopeType,
    scope_scope_id: str,
) -> Response[ListShopsByScopeResponse]:
    """Returns a list of shops for the given scope.

    Args:
        scope_type (ScopeType): The type of scope that identifies a shop.
        scope_scope_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListShopsByScopeResponse]
    """

    kwargs = _get_kwargs(
        scope_type=scope_type,
        scope_scope_id=scope_scope_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    scope_type: ScopeType,
    scope_scope_id: str,
) -> ListShopsByScopeResponse | None:
    """Returns a list of shops for the given scope.

    Args:
        scope_type (ScopeType): The type of scope that identifies a shop.
        scope_scope_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListShopsByScopeResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            scope_type=scope_type,
            scope_scope_id=scope_scope_id,
        )
    ).parsed
