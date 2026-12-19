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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.get_v1_groups_group_id_forums_category_id_posts_post_id_comments_limit import (
    GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit,
)
from ...models.get_v1_groups_group_id_forums_category_id_posts_post_id_comments_sort_order import (
    GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder,
)
from ...models.roblox_web_web_api_models_api_page_response_roblox_groups_client_post_comment_model import (
    RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel,
)
from ...types import Unset


def _get_kwargs(
    group_id: int,
    category_id: str,
    post_id: str,
    *,
    comment_id: str,
    limit: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["commentId"] = comment_id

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
        "url": "https://groups.roblox.com/v1/groups/{group_id}/forums/{category_id}/posts/{post_id}/comments".format(
            group_id=quote(str(group_id), safe=""),
            category_id=quote(str(category_id), safe=""),
            post_id=quote(str(post_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel | None:
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    category_id: str,
    post_id: str,
    *,
    client: AuthenticatedClient,
    comment_id: str,
    limit: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC,
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel]:
    """List Forum Post Comments

     Lists comments on a group forum post, or replies to a specific
    parent comment when `commentId` is provided. You need applicable
    forum-view permission and caller eligibility to read comments.

    - The service enforces a configurable maximum `limit` (default 25).
      Use `10` or `25` under default settings; larger values return
      `400`. The API ignores `sortOrder`.
    - Comments can include inline replies (default maximum 3), and media
      attachments can be omitted based on feature availability.

    Args:
        group_id (int):
        category_id (str):
        post_id (str):
        comment_id (str):
        limit (GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit | Unset):  Default:
            GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder | Unset):
            Default: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        category_id=category_id,
        post_id=post_id,
        comment_id=comment_id,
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
    category_id: str,
    post_id: str,
    *,
    client: AuthenticatedClient,
    comment_id: str,
    limit: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC,
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel | None:
    """List Forum Post Comments

     Lists comments on a group forum post, or replies to a specific
    parent comment when `commentId` is provided. You need applicable
    forum-view permission and caller eligibility to read comments.

    - The service enforces a configurable maximum `limit` (default 25).
      Use `10` or `25` under default settings; larger values return
      `400`. The API ignores `sortOrder`.
    - Comments can include inline replies (default maximum 3), and media
      attachments can be omitted based on feature availability.

    Args:
        group_id (int):
        category_id (str):
        post_id (str):
        comment_id (str):
        limit (GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit | Unset):  Default:
            GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder | Unset):
            Default: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel
    """

    return sync_detailed(
        group_id=group_id,
        category_id=category_id,
        post_id=post_id,
        client=client,
        comment_id=comment_id,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    category_id: str,
    post_id: str,
    *,
    client: AuthenticatedClient,
    comment_id: str,
    limit: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC,
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel]:
    """List Forum Post Comments

     Lists comments on a group forum post, or replies to a specific
    parent comment when `commentId` is provided. You need applicable
    forum-view permission and caller eligibility to read comments.

    - The service enforces a configurable maximum `limit` (default 25).
      Use `10` or `25` under default settings; larger values return
      `400`. The API ignores `sortOrder`.
    - Comments can include inline replies (default maximum 3), and media
      attachments can be omitted based on feature availability.

    Args:
        group_id (int):
        category_id (str):
        post_id (str):
        comment_id (str):
        limit (GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit | Unset):  Default:
            GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder | Unset):
            Default: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        category_id=category_id,
        post_id=post_id,
        comment_id=comment_id,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    category_id: str,
    post_id: str,
    *,
    client: AuthenticatedClient,
    comment_id: str,
    limit: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder
    | Unset = GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC,
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel | None:
    """List Forum Post Comments

     Lists comments on a group forum post, or replies to a specific
    parent comment when `commentId` is provided. You need applicable
    forum-view permission and caller eligibility to read comments.

    - The service enforces a configurable maximum `limit` (default 25).
      Use `10` or `25` under default settings; larger values return
      `400`. The API ignores `sortOrder`.
    - Comments can include inline replies (default maximum 3), and media
      attachments can be omitted based on feature availability.

    Args:
        group_id (int):
        category_id (str):
        post_id (str):
        comment_id (str):
        limit (GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit | Unset):  Default:
            GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder | Unset):
            Default: GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsClientPostCommentModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            category_id=category_id,
            post_id=post_id,
            client=client,
            comment_id=comment_id,
            limit=limit,
            cursor=cursor,
            sort_order=sort_order,
        )
    ).parsed
