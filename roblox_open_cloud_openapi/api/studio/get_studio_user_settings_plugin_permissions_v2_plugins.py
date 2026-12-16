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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 3000}}, 'x-roblox-scopes': [{'name': 'studio.plugin-permission:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Studio'}
"""


from ...models.plugin_permission_response_collection_paginated_response import (
    PluginPermissionResponseCollectionPaginatedResponse,
)
from ...types import Unset


def _get_kwargs(
    *,
    permission_type: str | Unset = "",
    cursor: str | Unset = UNSET,
    page_size: int | Unset = 10,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["permissionType"] = permission_type

    params["cursor"] = cursor

    params["pageSize"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/studio-user-settings/plugin-permissions/v2/plugins",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PluginPermissionResponseCollectionPaginatedResponse | None:
    if response.status_code == 200:
        response_200 = PluginPermissionResponseCollectionPaginatedResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PluginPermissionResponseCollectionPaginatedResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    permission_type: str | Unset = "",
    cursor: str | Unset = UNSET,
    page_size: int | Unset = 10,
) -> Response[Any | PluginPermissionResponseCollectionPaginatedResponse]:
    """Get all plugin permissions for a user and a specified plugin permission type.
    If permissionType is not specified, the default permission type returned will be ScriptInjection for
    backwards compatability.

    Args:
        permission_type (str | Unset):  Default: ''.
        cursor (str | Unset):
        page_size (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PluginPermissionResponseCollectionPaginatedResponse]
    """

    kwargs = _get_kwargs(
        permission_type=permission_type,
        cursor=cursor,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    permission_type: str | Unset = "",
    cursor: str | Unset = UNSET,
    page_size: int | Unset = 10,
) -> Any | PluginPermissionResponseCollectionPaginatedResponse | None:
    """Get all plugin permissions for a user and a specified plugin permission type.
    If permissionType is not specified, the default permission type returned will be ScriptInjection for
    backwards compatability.

    Args:
        permission_type (str | Unset):  Default: ''.
        cursor (str | Unset):
        page_size (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PluginPermissionResponseCollectionPaginatedResponse
    """

    return sync_detailed(
        client=client,
        permission_type=permission_type,
        cursor=cursor,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    permission_type: str | Unset = "",
    cursor: str | Unset = UNSET,
    page_size: int | Unset = 10,
) -> Response[Any | PluginPermissionResponseCollectionPaginatedResponse]:
    """Get all plugin permissions for a user and a specified plugin permission type.
    If permissionType is not specified, the default permission type returned will be ScriptInjection for
    backwards compatability.

    Args:
        permission_type (str | Unset):  Default: ''.
        cursor (str | Unset):
        page_size (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PluginPermissionResponseCollectionPaginatedResponse]
    """

    kwargs = _get_kwargs(
        permission_type=permission_type,
        cursor=cursor,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    permission_type: str | Unset = "",
    cursor: str | Unset = UNSET,
    page_size: int | Unset = 10,
) -> Any | PluginPermissionResponseCollectionPaginatedResponse | None:
    """Get all plugin permissions for a user and a specified plugin permission type.
    If permissionType is not specified, the default permission type returned will be ScriptInjection for
    backwards compatability.

    Args:
        permission_type (str | Unset):  Default: ''.
        cursor (str | Unset):
        page_size (int | Unset):  Default: 10.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PluginPermissionResponseCollectionPaginatedResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            permission_type=permission_type,
            cursor=cursor,
            page_size=page_size,
        )
    ).parsed
