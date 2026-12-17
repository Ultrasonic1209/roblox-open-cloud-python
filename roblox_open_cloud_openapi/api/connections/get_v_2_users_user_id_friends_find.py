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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Connections'}
"""


from ...models.get_v2_users_user_id_friends_find_find_friends_type import GetV2UsersUserIdFriendsFindFindFriendsType
from ...models.get_v2_users_user_id_friends_find_user_sort import GetV2UsersUserIdFriendsFindUserSort
from ...models.roblox_paging_cursored_paged_result_roblox_friends_api_models_response_scoped_friend_response import (
    RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse,
)
from ...types import Unset


def _get_kwargs(
    user_id: str,
    *,
    user_sort: GetV2UsersUserIdFriendsFindUserSort | Unset = GetV2UsersUserIdFriendsFindUserSort.VALUE_2,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
    find_friends_type: GetV2UsersUserIdFriendsFindFindFriendsType
    | Unset = GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_user_sort: int | Unset = UNSET
    if not isinstance(user_sort, Unset):
        json_user_sort = user_sort.value

    params["userSort"] = json_user_sort

    params["cursor"] = cursor

    params["limit"] = limit

    json_find_friends_type: int | Unset = UNSET
    if not isinstance(find_friends_type, Unset):
        json_find_friends_type = find_friends_type.value

    params["findFriendsType"] = json_find_friends_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://friends.roblox.com/v2/users/{user_id}/friends/find".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse | None:
    if response.status_code == 200:
        response_200 = RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse.from_dict(
            response.json()
        )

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
) -> Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    user_sort: GetV2UsersUserIdFriendsFindUserSort | Unset = GetV2UsersUserIdFriendsFindUserSort.VALUE_2,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
    find_friends_type: GetV2UsersUserIdFriendsFindFindFriendsType
    | Unset = GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0,
) -> Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse]:
    """Get a paginated list of all friends for the specified user.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        user_sort (GetV2UsersUserIdFriendsFindUserSort | Unset):  Default:
            GetV2UsersUserIdFriendsFindUserSort.VALUE_2.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.
        find_friends_type (GetV2UsersUserIdFriendsFindFindFriendsType | Unset):  Default:
            GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        user_sort=user_sort,
        cursor=cursor,
        limit=limit,
        find_friends_type=find_friends_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: str,
    *,
    client: AuthenticatedClient,
    user_sort: GetV2UsersUserIdFriendsFindUserSort | Unset = GetV2UsersUserIdFriendsFindUserSort.VALUE_2,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
    find_friends_type: GetV2UsersUserIdFriendsFindFindFriendsType
    | Unset = GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0,
) -> Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse | None:
    """Get a paginated list of all friends for the specified user.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        user_sort (GetV2UsersUserIdFriendsFindUserSort | Unset):  Default:
            GetV2UsersUserIdFriendsFindUserSort.VALUE_2.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.
        find_friends_type (GetV2UsersUserIdFriendsFindFindFriendsType | Unset):  Default:
            GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        user_sort=user_sort,
        cursor=cursor,
        limit=limit,
        find_friends_type=find_friends_type,
    ).parsed


async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    user_sort: GetV2UsersUserIdFriendsFindUserSort | Unset = GetV2UsersUserIdFriendsFindUserSort.VALUE_2,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
    find_friends_type: GetV2UsersUserIdFriendsFindFindFriendsType
    | Unset = GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0,
) -> Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse]:
    """Get a paginated list of all friends for the specified user.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        user_sort (GetV2UsersUserIdFriendsFindUserSort | Unset):  Default:
            GetV2UsersUserIdFriendsFindUserSort.VALUE_2.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.
        find_friends_type (GetV2UsersUserIdFriendsFindFindFriendsType | Unset):  Default:
            GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        user_sort=user_sort,
        cursor=cursor,
        limit=limit,
        find_friends_type=find_friends_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient,
    user_sort: GetV2UsersUserIdFriendsFindUserSort | Unset = GetV2UsersUserIdFriendsFindUserSort.VALUE_2,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 50,
    find_friends_type: GetV2UsersUserIdFriendsFindFindFriendsType
    | Unset = GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0,
) -> Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse | None:
    """Get a paginated list of all friends for the specified user.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        user_sort (GetV2UsersUserIdFriendsFindUserSort | Unset):  Default:
            GetV2UsersUserIdFriendsFindUserSort.VALUE_2.
        cursor (str | Unset):
        limit (int | Unset):  Default: 50.
        find_friends_type (GetV2UsersUserIdFriendsFindFindFriendsType | Unset):  Default:
            GetV2UsersUserIdFriendsFindFindFriendsType.VALUE_0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseScopedFriendResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            user_sort=user_sort,
            cursor=cursor,
            limit=limit,
            find_friends_type=find_friends_type,
        )
    ).parsed
