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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 20}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 300}}, 'x-roblox-scopes': [{'name': 'group.membership:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_groups_api_models_response_api_search_page_response_roblox_groups_api_user_group_roles_response import (
    RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse,
)
from ...types import Unset


def _get_kwargs(
    group_id: int,
    *,
    query: str,
    limit: int,
    cursor: str,
    include_roles: bool | Unset = False,
    include_private: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["query"] = query

    params["limit"] = limit

    params["cursor"] = cursor

    params["includeRoles"] = include_roles

    params["includePrivate"] = include_private

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://groups.roblox.com/v2/groups/{group_id}/users/search".format(
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse | None:
    if response.status_code == 200:
        response_200 = (
            RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse.from_dict(
                response.json()
            )
        )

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    query: str,
    limit: int,
    cursor: str,
    include_roles: bool | Unset = False,
    include_private: bool | Unset = False,
) -> Response[Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse]:
    """Search Group Members

     Searches members by username or display name. You must be
    authenticated. If the member list is private, you must also belong
    to the group.

    Args:
        group_id (int):
        query (str):
        limit (int):
        cursor (str):
        include_roles (bool | Unset):  Default: False.
        include_private (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        query=query,
        limit=limit,
        cursor=cursor,
        include_roles=include_roles,
        include_private=include_private,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    *,
    client: AuthenticatedClient,
    query: str,
    limit: int,
    cursor: str,
    include_roles: bool | Unset = False,
    include_private: bool | Unset = False,
) -> Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse | None:
    """Search Group Members

     Searches members by username or display name. You must be
    authenticated. If the member list is private, you must also belong
    to the group.

    Args:
        group_id (int):
        query (str):
        limit (int):
        cursor (str):
        include_roles (bool | Unset):  Default: False.
        include_private (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        query=query,
        limit=limit,
        cursor=cursor,
        include_roles=include_roles,
        include_private=include_private,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    query: str,
    limit: int,
    cursor: str,
    include_roles: bool | Unset = False,
    include_private: bool | Unset = False,
) -> Response[Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse]:
    """Search Group Members

     Searches members by username or display name. You must be
    authenticated. If the member list is private, you must also belong
    to the group.

    Args:
        group_id (int):
        query (str):
        limit (int):
        cursor (str):
        include_roles (bool | Unset):  Default: False.
        include_private (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        query=query,
        limit=limit,
        cursor=cursor,
        include_roles=include_roles,
        include_private=include_private,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    query: str,
    limit: int,
    cursor: str,
    include_roles: bool | Unset = False,
    include_private: bool | Unset = False,
) -> Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse | None:
    """Search Group Members

     Searches members by username or display name. You must be
    authenticated. If the member list is private, you must also belong
    to the group.

    Args:
        group_id (int):
        query (str):
        limit (int):
        cursor (str):
        include_roles (bool | Unset):  Default: False.
        include_private (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiModelsResponseApiSearchPageResponseRobloxGroupsApiUserGroupRolesResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            query=query,
            limit=limit,
            cursor=cursor,
            include_roles=include_roles,
            include_private=include_private,
        )
    ).parsed
