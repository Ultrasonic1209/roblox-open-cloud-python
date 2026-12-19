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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 90}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'group.permission:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.roblox_groups_api_resolved_permissions_for_entity_response import (
    RobloxGroupsApiResolvedPermissionsForEntityResponse,
)


def _get_kwargs(
    entity_type: str,
    entity_id: str,
    *,
    group_id: int,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["groupId"] = group_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://groups.roblox.com/v2/{entity_type}/{entity_id}/permissions/resolved".format(
            entity_type=quote(str(entity_type), safe=""),
            entity_id=quote(str(entity_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiResolvedPermissionsForEntityResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGroupsApiResolvedPermissionsForEntityResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGroupsApiResolvedPermissionsForEntityResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    entity_type: str,
    entity_id: str,
    *,
    client: AuthenticatedClient,
    group_id: int,
) -> Response[Any | RobloxGroupsApiResolvedPermissionsForEntityResponse]:
    """Get Resolved Permissions

     Gets your permissions on a group or one of its entities. You must be
    authenticated.

    - Omit `entityType` and `entityId` to get permissions on the group
      itself.
    - If you omit `groupId`, set `entityType` to `universes`.

    Args:
        entity_type (str):
        entity_id (str):
        group_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiResolvedPermissionsForEntityResponse]
    """

    kwargs = _get_kwargs(
        entity_type=entity_type,
        entity_id=entity_id,
        group_id=group_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    entity_type: str,
    entity_id: str,
    *,
    client: AuthenticatedClient,
    group_id: int,
) -> Any | RobloxGroupsApiResolvedPermissionsForEntityResponse | None:
    """Get Resolved Permissions

     Gets your permissions on a group or one of its entities. You must be
    authenticated.

    - Omit `entityType` and `entityId` to get permissions on the group
      itself.
    - If you omit `groupId`, set `entityType` to `universes`.

    Args:
        entity_type (str):
        entity_id (str):
        group_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiResolvedPermissionsForEntityResponse
    """

    return sync_detailed(
        entity_type=entity_type,
        entity_id=entity_id,
        client=client,
        group_id=group_id,
    ).parsed


async def asyncio_detailed(
    entity_type: str,
    entity_id: str,
    *,
    client: AuthenticatedClient,
    group_id: int,
) -> Response[Any | RobloxGroupsApiResolvedPermissionsForEntityResponse]:
    """Get Resolved Permissions

     Gets your permissions on a group or one of its entities. You must be
    authenticated.

    - Omit `entityType` and `entityId` to get permissions on the group
      itself.
    - If you omit `groupId`, set `entityType` to `universes`.

    Args:
        entity_type (str):
        entity_id (str):
        group_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiResolvedPermissionsForEntityResponse]
    """

    kwargs = _get_kwargs(
        entity_type=entity_type,
        entity_id=entity_id,
        group_id=group_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    entity_type: str,
    entity_id: str,
    *,
    client: AuthenticatedClient,
    group_id: int,
) -> Any | RobloxGroupsApiResolvedPermissionsForEntityResponse | None:
    """Get Resolved Permissions

     Gets your permissions on a group or one of its entities. You must be
    authenticated.

    - Omit `entityType` and `entityId` to get permissions on the group
      itself.
    - If you omit `groupId`, set `entityType` to `universes`.

    Args:
        entity_type (str):
        entity_id (str):
        group_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiResolvedPermissionsForEntityResponse
    """

    return (
        await asyncio_detailed(
            entity_type=entity_type,
            entity_id=entity_id,
            client=client,
            group_id=group_id,
        )
    ).parsed
