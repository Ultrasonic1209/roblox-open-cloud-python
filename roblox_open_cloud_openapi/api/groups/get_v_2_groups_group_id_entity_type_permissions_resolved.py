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


from ...models.get_v2_groups_group_id_entity_type_permissions_resolved_limit import (
    GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit,
)
from ...models.get_v2_groups_group_id_entity_type_permissions_resolved_sort_order import (
    GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder,
)
from ...models.roblox_web_web_api_models_api_page_response_roblox_groups_api_models_response_resolved_permissions_for_entity_page_item_response import (
    RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse,
)
from ...types import Unset


def _get_kwargs(
    group_id: int,
    entity_type: str,
    *,
    limit: GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_limit: int | Unset = UNSET
    if not isinstance(limit, Unset):
        json_limit = limit.value

    params["limit"] = json_limit

    params["cursor"] = cursor

    json_sort_order: str | Unset = UNSET
    if not isinstance(sort_order, Unset):
        json_sort_order = sort_order.value

    params["sortOrder"] = json_sort_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://groups.roblox.com/v2/groups/{group_id}/{entity_type}/permissions/resolved".format(
            group_id=quote(str(group_id), safe=""),
            entity_type=quote(str(entity_type), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    Any
    | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse
    | None
):
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse.from_dict(
            response.json()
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

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    entity_type: str,
    *,
    client: AuthenticatedClient,
    limit: GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC,
) -> Response[
    Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse
]:
    """List Resolved Permissions for Group Roles

     Lists the group's roles and your permissions on each role. You must
    be authenticated. The response includes private roles you can view.

    All roles appear on one page. The API ignores `limit` and `cursor`
    and returns no page cursors. Use `sortOrder` to order the roles.

    Args:
        group_id (int):
        entity_type (str):
        limit (GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit | Unset):  Default:
            GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder | Unset):  Default:
            GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        entity_type=entity_type,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    entity_type: str,
    *,
    client: AuthenticatedClient,
    limit: GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC,
) -> (
    Any
    | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse
    | None
):
    """List Resolved Permissions for Group Roles

     Lists the group's roles and your permissions on each role. You must
    be authenticated. The response includes private roles you can view.

    All roles appear on one page. The API ignores `limit` and `cursor`
    and returns no page cursors. Use `sortOrder` to order the roles.

    Args:
        group_id (int):
        entity_type (str):
        limit (GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit | Unset):  Default:
            GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder | Unset):  Default:
            GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse
    """

    return sync_detailed(
        group_id=group_id,
        entity_type=entity_type,
        client=client,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    entity_type: str,
    *,
    client: AuthenticatedClient,
    limit: GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC,
) -> Response[
    Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse
]:
    """List Resolved Permissions for Group Roles

     Lists the group's roles and your permissions on each role. You must
    be authenticated. The response includes private roles you can view.

    All roles appear on one page. The API ignores `limit` and `cursor`
    and returns no page cursors. Use `sortOrder` to order the roles.

    Args:
        group_id (int):
        entity_type (str):
        limit (GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit | Unset):  Default:
            GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder | Unset):  Default:
            GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        entity_type=entity_type,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    entity_type: str,
    *,
    client: AuthenticatedClient,
    limit: GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder
    | Unset = GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC,
) -> (
    Any
    | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse
    | None
):
    """List Resolved Permissions for Group Roles

     Lists the group's roles and your permissions on each role. You must
    be authenticated. The response includes private roles you can view.

    All roles appear on one page. The API ignores `limit` and `cursor`
    and returns no page cursors. Use `sortOrder` to order the roles.

    Args:
        group_id (int):
        entity_type (str):
        limit (GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit | Unset):  Default:
            GetV2GroupsGroupIdEntityTypePermissionsResolvedLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder | Unset):  Default:
            GetV2GroupsGroupIdEntityTypePermissionsResolvedSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiModelsResponseResolvedPermissionsForEntityPageItemResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            entity_type=entity_type,
            client=client,
            limit=limit,
            cursor=cursor,
            sort_order=sort_order,
        )
    ).parsed
