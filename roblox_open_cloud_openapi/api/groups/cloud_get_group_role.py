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
from ...types import Response

"""
{'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-scopes': [{'description': 'Required to view permissions in non-guest roles.', 'name': 'group:read'}], 'x-roblox-docs': {'category': 'Users and groups', 'methodProperties': {'scopes': []}, 'resource': {'$ref': '#/components/schemas/GroupRole', 'name': 'GroupRole'}}, 'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 300}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-primary-feature': 'Groups', 'x-roblox-alternative-for': [{'httpMethod': 'GET', 'path': '/v1/groups/{groupId}/membership', 'hostname': 'groups.roblox.com'}]}
"""


from ...models.group_role import GroupRole


def _get_kwargs(
    group_id: str,
    role_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/groups/{group_id}/roles/{role_id}".format(
            group_id=quote(str(group_id), safe=""),
            role_id=quote(str(role_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> GroupRole | None:
    if response.status_code == 200:
        response_200 = GroupRole.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[GroupRole]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    role_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[GroupRole]:
    """Get Group Role

     Get the group role

    Args:
        group_id (str):
        role_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GroupRole]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        role_id=role_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: str,
    role_id: str,
    *,
    client: AuthenticatedClient,
) -> GroupRole | None:
    """Get Group Role

     Get the group role

    Args:
        group_id (str):
        role_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GroupRole
    """

    return sync_detailed(
        group_id=group_id,
        role_id=role_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    group_id: str,
    role_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[GroupRole]:
    """Get Group Role

     Get the group role

    Args:
        group_id (str):
        role_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GroupRole]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        role_id=role_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: str,
    role_id: str,
    *,
    client: AuthenticatedClient,
) -> GroupRole | None:
    """Get Group Role

     Get the group role

    Args:
        group_id (str):
        role_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GroupRole
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            role_id=role_id,
            client=client,
        )
    ).parsed
