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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Bans and blocks'}
"""


from ...models.get_v1_groups_group_id_blocked_keywords_limit import GetV1GroupsGroupIdBlockedKeywordsLimit
from ...models.get_v1_groups_group_id_blocked_keywords_sort_order import GetV1GroupsGroupIdBlockedKeywordsSortOrder
from ...models.roblox_groups_api_blocked_keyword_page_response_roblox_groups_client_blocked_keyword_model import (
    RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel,
)
from ...types import Unset


def _get_kwargs(
    group_id: int,
    *,
    limit: GetV1GroupsGroupIdBlockedKeywordsLimit | Unset = GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset = GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC,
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
        "url": "https://groups.roblox.com/v1/groups/{group_id}/blocked-keywords".format(
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel | None:
    if response.status_code == 200:
        response_200 = RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel.from_dict(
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

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel]:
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
    limit: GetV1GroupsGroupIdBlockedKeywordsLimit | Unset = GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset = GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC,
) -> Response[Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel]:
    """List Group Blocked Keywords

     Lists active blocked keywords for a group, along with the total
    active keyword count.

    - You must be authenticated, have permission to view or manage the
      keyword block list, and not be banned from the group.
    - The API ignores `sortOrder`.

    Args:
        group_id (int):
        limit (GetV1GroupsGroupIdBlockedKeywordsLimit | Unset):  Default:
            GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset):  Default:
            GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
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
    *,
    client: AuthenticatedClient,
    limit: GetV1GroupsGroupIdBlockedKeywordsLimit | Unset = GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset = GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC,
) -> Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel | None:
    """List Group Blocked Keywords

     Lists active blocked keywords for a group, along with the total
    active keyword count.

    - You must be authenticated, have permission to view or manage the
      keyword block list, and not be banned from the group.
    - The API ignores `sortOrder`.

    Args:
        group_id (int):
        limit (GetV1GroupsGroupIdBlockedKeywordsLimit | Unset):  Default:
            GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset):  Default:
            GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    limit: GetV1GroupsGroupIdBlockedKeywordsLimit | Unset = GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset = GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC,
) -> Response[Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel]:
    """List Group Blocked Keywords

     Lists active blocked keywords for a group, along with the total
    active keyword count.

    - You must be authenticated, have permission to view or manage the
      keyword block list, and not be banned from the group.
    - The API ignores `sortOrder`.

    Args:
        group_id (int):
        limit (GetV1GroupsGroupIdBlockedKeywordsLimit | Unset):  Default:
            GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset):  Default:
            GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    limit: GetV1GroupsGroupIdBlockedKeywordsLimit | Unset = GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset = GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC,
) -> Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel | None:
    """List Group Blocked Keywords

     Lists active blocked keywords for a group, along with the total
    active keyword count.

    - You must be authenticated, have permission to view or manage the
      keyword block list, and not be banned from the group.
    - The API ignores `sortOrder`.

    Args:
        group_id (int):
        limit (GetV1GroupsGroupIdBlockedKeywordsLimit | Unset):  Default:
            GetV1GroupsGroupIdBlockedKeywordsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdBlockedKeywordsSortOrder | Unset):  Default:
            GetV1GroupsGroupIdBlockedKeywordsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiBlockedKeywordPageResponseRobloxGroupsClientBlockedKeywordModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            limit=limit,
            cursor=cursor,
            sort_order=sort_order,
        )
    ).parsed
