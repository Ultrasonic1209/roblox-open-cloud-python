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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-scopes': [{'description': 'Required to view permissions in non-guest roles.', 'name': 'group:read'}], 'x-roblox-docs': {'category': 'Users and groups', 'methodProperties': {'scopes': []}, 'resource': {'$ref': '#/components/schemas/GroupRole', 'name': 'GroupRole'}}, 'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 300}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-primary-feature': 'Groups', 'x-roblox-alternative-for': [{'httpMethod': 'GET', 'path': '/v1/groups/{groupId}/roles', 'hostname': 'groups.roblox.com'}, {'httpMethod': 'GET', 'path': '/v1/groups/{groupId}/roles/{roleSetId}/permissions', 'hostname': 'groups.roblox.com'}, {'httpMethod': 'GET', 'path': '/v1/groups/{groupId}/roles/guest/permissions', 'hostname': 'groups.roblox.com'}, {'httpMethod': 'GET', 'path': '/v1/groups/{groupId}/roles/permissions', 'hostname': 'groups.roblox.com'}, {'httpMethod': 'GET', 'path': '/v1/groups/{groupId}/users/{userId}/permissions', 'hostname': 'groups.roblox.com'}, {'httpMethod': 'GET', 'path': '/v2/users/{userId}/groups/roles', 'hostname': 'groups.roblox.com'}]}
"""


from ...models.list_group_roles_response import ListGroupRolesResponse
from ...types import Unset


def _get_kwargs(
    group_id: str,
    *,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["maxPageSize"] = max_page_size

    params["pageToken"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/groups/{group_id}/roles".format(
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ListGroupRolesResponse | None:
    if response.status_code == 200:
        response_200 = ListGroupRolesResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListGroupRolesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListGroupRolesResponse]:
    """List Group Roles

     List roles in a group.

    Roles can be public or private. The response includes private roles and
    their fields only when the acting user is permitted to view them. The
    endpoint does not provide a public-roles-only view.

    The permissions field for roles is viewable based on the requester's access
    and scopes.

    Permissions for the guest role are always visible - a scope is not needed.

    If the requester is a member of the group and has the `group:read` scope,
    permissions in their role are visible.

    If the requester is the owner of the group and has the `group:read` scope,
    permissions in all roles are visible.

    Args:
        group_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListGroupRolesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        max_page_size=max_page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListGroupRolesResponse | None:
    """List Group Roles

     List roles in a group.

    Roles can be public or private. The response includes private roles and
    their fields only when the acting user is permitted to view them. The
    endpoint does not provide a public-roles-only view.

    The permissions field for roles is viewable based on the requester's access
    and scopes.

    Permissions for the guest role are always visible - a scope is not needed.

    If the requester is a member of the group and has the `group:read` scope,
    permissions in their role are visible.

    If the requester is the owner of the group and has the `group:read` scope,
    permissions in all roles are visible.

    Args:
        group_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListGroupRolesResponse
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        max_page_size=max_page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    group_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListGroupRolesResponse]:
    """List Group Roles

     List roles in a group.

    Roles can be public or private. The response includes private roles and
    their fields only when the acting user is permitted to view them. The
    endpoint does not provide a public-roles-only view.

    The permissions field for roles is viewable based on the requester's access
    and scopes.

    Permissions for the guest role are always visible - a scope is not needed.

    If the requester is a member of the group and has the `group:read` scope,
    permissions in their role are visible.

    If the requester is the owner of the group and has the `group:read` scope,
    permissions in all roles are visible.

    Args:
        group_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListGroupRolesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        max_page_size=max_page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListGroupRolesResponse | None:
    """List Group Roles

     List roles in a group.

    Roles can be public or private. The response includes private roles and
    their fields only when the acting user is permitted to view them. The
    endpoint does not provide a public-roles-only view.

    The permissions field for roles is viewable based on the requester's access
    and scopes.

    Permissions for the guest role are always visible - a scope is not needed.

    If the requester is a member of the group and has the `group:read` scope,
    permissions in their role are visible.

    If the requester is the owner of the group and has the `group:read` scope,
    permissions in all roles are visible.

    Args:
        group_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListGroupRolesResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            max_page_size=max_page_size,
            page_token=page_token,
        )
    ).parsed
