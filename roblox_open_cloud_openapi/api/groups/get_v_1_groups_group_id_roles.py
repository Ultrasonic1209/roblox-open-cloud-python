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
{'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/cloud/v2/groups/{group_id}/roles', 'httpMethod': 'GET', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/groups#Cloud_ListGroupRoles'}], 'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 400}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 800}}, 'x-roblox-scopes': [{'name': 'group.role:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_groups_api_group_all_roles_response import RobloxGroupsApiGroupAllRolesResponse


def _get_kwargs(
    group_id: int,
    *,
    include_private: bool,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["includePrivate"] = include_private

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/roles".format(
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiGroupAllRolesResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGroupsApiGroupAllRolesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGroupsApiGroupAllRolesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/groups#groups_get_v1_groups__groupId__roles"
)
def sync_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    include_private: bool,
) -> Response[Any | RobloxGroupsApiGroupAllRolesResponse]:
    """Gets the roles of a group. Each role includes its member count. Private roles are absent unless the
    caller asks for them and can view private roles in the group. Role descriptions are returned only
    when the caller can change member ranks in the group. Callers get an error when the group does not
    exist. A locked group still returns its roles.

    Args:
        group_id (int):
        include_private (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiGroupAllRolesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        include_private=include_private,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/groups#groups_get_v1_groups__groupId__roles"
)
def sync(
    group_id: int,
    *,
    client: AuthenticatedClient,
    include_private: bool,
) -> Any | RobloxGroupsApiGroupAllRolesResponse | None:
    """Gets the roles of a group. Each role includes its member count. Private roles are absent unless the
    caller asks for them and can view private roles in the group. Role descriptions are returned only
    when the caller can change member ranks in the group. Callers get an error when the group does not
    exist. A locked group still returns its roles.

    Args:
        group_id (int):
        include_private (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiGroupAllRolesResponse
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        include_private=include_private,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/groups#groups_get_v1_groups__groupId__roles"
)
async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    include_private: bool,
) -> Response[Any | RobloxGroupsApiGroupAllRolesResponse]:
    """Gets the roles of a group. Each role includes its member count. Private roles are absent unless the
    caller asks for them and can view private roles in the group. Role descriptions are returned only
    when the caller can change member ranks in the group. Callers get an error when the group does not
    exist. A locked group still returns its roles.

    Args:
        group_id (int):
        include_private (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiGroupAllRolesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        include_private=include_private,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/groups#groups_get_v1_groups__groupId__roles"
)
async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    include_private: bool,
) -> Any | RobloxGroupsApiGroupAllRolesResponse | None:
    """Gets the roles of a group. Each role includes its member count. Private roles are absent unless the
    caller asks for them and can view private roles in the group. Role descriptions are returned only
    when the caller can change member ranks in the group. Callers get an error when the group does not
    exist. A locked group still returns its roles.

    Args:
        group_id (int):
        include_private (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiGroupAllRolesResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            include_private=include_private,
        )
    ).parsed
