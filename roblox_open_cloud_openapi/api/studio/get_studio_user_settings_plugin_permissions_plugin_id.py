from http import HTTPStatus
from typing import TYPE_CHECKING, Any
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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 3000}}, 'x-roblox-scopes': [{'name': 'studio.plugin-permission:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Studio'}
"""


from ...models.plugin_permission_response import PluginPermissionResponse
from ...types import Unset


def _get_kwargs(
    plugin_id: int,
    *,
    permission_type: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["permissionType"] = permission_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/studio-user-settings/plugin-permissions/{plugin_id}".format(
            plugin_id=quote(str(plugin_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> list[PluginPermissionResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = PluginPermissionResponse.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[list[PluginPermissionResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    plugin_id: int,
    *,
    client: AuthenticatedClient,
    permission_type: str | Unset = UNSET,
) -> Response[list[PluginPermissionResponse]]:
    """Get plugin permissions for a user and plugin.
    If permissionType is not specified, retrieve all plugin permission types for the plugin.
    Otherwise, only retrieve plugin permissions for the plugin and the specified plugin permission type.

    Args:
        plugin_id (int):
        permission_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PluginPermissionResponse]]
    """

    kwargs = _get_kwargs(
        plugin_id=plugin_id,
        permission_type=permission_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    plugin_id: int,
    *,
    client: AuthenticatedClient,
    permission_type: str | Unset = UNSET,
) -> list[PluginPermissionResponse] | None:
    """Get plugin permissions for a user and plugin.
    If permissionType is not specified, retrieve all plugin permission types for the plugin.
    Otherwise, only retrieve plugin permissions for the plugin and the specified plugin permission type.

    Args:
        plugin_id (int):
        permission_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PluginPermissionResponse]
    """

    return sync_detailed(
        plugin_id=plugin_id,
        client=client,
        permission_type=permission_type,
    ).parsed


async def asyncio_detailed(
    plugin_id: int,
    *,
    client: AuthenticatedClient,
    permission_type: str | Unset = UNSET,
) -> Response[list[PluginPermissionResponse]]:
    """Get plugin permissions for a user and plugin.
    If permissionType is not specified, retrieve all plugin permission types for the plugin.
    Otherwise, only retrieve plugin permissions for the plugin and the specified plugin permission type.

    Args:
        plugin_id (int):
        permission_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list[PluginPermissionResponse]]
    """

    kwargs = _get_kwargs(
        plugin_id=plugin_id,
        permission_type=permission_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    plugin_id: int,
    *,
    client: AuthenticatedClient,
    permission_type: str | Unset = UNSET,
) -> list[PluginPermissionResponse] | None:
    """Get plugin permissions for a user and plugin.
    If permissionType is not specified, retrieve all plugin permission types for the plugin.
    Otherwise, only retrieve plugin permissions for the plugin and the specified plugin permission type.

    Args:
        plugin_id (int):
        permission_type (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list[PluginPermissionResponse]
    """

    return (
        await asyncio_detailed(
            plugin_id=plugin_id,
            client=client,
            permission_type=permission_type,
        )
    ).parsed
