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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 90}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'group.permission:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_groups_api_role_permissions_for_entity_response import (
    RobloxGroupsApiRolePermissionsForEntityResponse,
)


def _get_kwargs(
    group_id: int,
    role_id: int,
    *,
    entity_type: str,
    entity_id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["entityType"] = entity_type

    params["entityId"] = entity_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://groups.roblox.com/v2/groups/{group_id}/roles/{role_id}/permissions".format(
            group_id=quote(str(group_id), safe=""),
            role_id=quote(str(role_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiRolePermissionsForEntityResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGroupsApiRolePermissionsForEntityResponse.from_dict(response.json())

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
) -> Response[Any | RobloxGroupsApiRolePermissionsForEntityResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    role_id: int,
    *,
    client: AuthenticatedClient,
    entity_type: str,
    entity_id: str,
) -> Response[Any | RobloxGroupsApiRolePermissionsForEntityResponse]:
    """Get Group Role Permissions

     Gets a role's permissions on a group, one of its experiences, or a
    forum category. Omit `entityType` and `entityId` to get permissions
    on the group itself.

    The group owner can view any role's permissions. Other callers need
    permission to view role permissions and must outrank the target
    role. If you can both view and edit role permissions, you can also
    view permissions for your highest role.

    Args:
        group_id (int):
        role_id (int):
        entity_type (str):
        entity_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiRolePermissionsForEntityResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        role_id=role_id,
        entity_type=entity_type,
        entity_id=entity_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    role_id: int,
    *,
    client: AuthenticatedClient,
    entity_type: str,
    entity_id: str,
) -> Any | RobloxGroupsApiRolePermissionsForEntityResponse | None:
    """Get Group Role Permissions

     Gets a role's permissions on a group, one of its experiences, or a
    forum category. Omit `entityType` and `entityId` to get permissions
    on the group itself.

    The group owner can view any role's permissions. Other callers need
    permission to view role permissions and must outrank the target
    role. If you can both view and edit role permissions, you can also
    view permissions for your highest role.

    Args:
        group_id (int):
        role_id (int):
        entity_type (str):
        entity_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiRolePermissionsForEntityResponse
    """

    return sync_detailed(
        group_id=group_id,
        role_id=role_id,
        client=client,
        entity_type=entity_type,
        entity_id=entity_id,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    role_id: int,
    *,
    client: AuthenticatedClient,
    entity_type: str,
    entity_id: str,
) -> Response[Any | RobloxGroupsApiRolePermissionsForEntityResponse]:
    """Get Group Role Permissions

     Gets a role's permissions on a group, one of its experiences, or a
    forum category. Omit `entityType` and `entityId` to get permissions
    on the group itself.

    The group owner can view any role's permissions. Other callers need
    permission to view role permissions and must outrank the target
    role. If you can both view and edit role permissions, you can also
    view permissions for your highest role.

    Args:
        group_id (int):
        role_id (int):
        entity_type (str):
        entity_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiRolePermissionsForEntityResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        role_id=role_id,
        entity_type=entity_type,
        entity_id=entity_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    role_id: int,
    *,
    client: AuthenticatedClient,
    entity_type: str,
    entity_id: str,
) -> Any | RobloxGroupsApiRolePermissionsForEntityResponse | None:
    """Get Group Role Permissions

     Gets a role's permissions on a group, one of its experiences, or a
    forum category. Omit `entityType` and `entityId` to get permissions
    on the group itself.

    The group owner can view any role's permissions. Other callers need
    permission to view role permissions and must outrank the target
    role. If you can both view and edit role permissions, you can also
    view permissions for your highest role.

    Args:
        group_id (int):
        role_id (int):
        entity_type (str):
        entity_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiRolePermissionsForEntityResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            role_id=role_id,
            client=client,
            entity_type=entity_type,
            entity_id=entity_id,
        )
    ).parsed
