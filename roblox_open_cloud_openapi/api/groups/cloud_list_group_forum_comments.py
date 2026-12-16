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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-scopes': [{'name': 'group-forum:read', 'targetResourceSpecifier': ''}, {'name': 'group-forum:read'}], 'x-roblox-docs': {'category': 'Users and groups', 'methodProperties': {'scopes': ['group-forum:read']}, 'resource': {'$ref': '#/components/schemas/GroupForumComment', 'name': 'GroupForumComment'}}, 'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 150}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 30}}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.list_group_forum_comments_response import ListGroupForumCommentsResponse
from ...types import Unset


def _get_kwargs(
    group_id: str,
    forum_category_id: str,
    post_id: str,
    *,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["maxPageSize"] = max_page_size

    params["pageToken"] = page_token

    params["filter"] = filter_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/groups/{group_id}/forum-categories/{forum_category_id}/posts/{post_id}/comments".format(
            group_id=quote(str(group_id), safe=""),
            forum_category_id=quote(str(forum_category_id), safe=""),
            post_id=quote(str(post_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListGroupForumCommentsResponse | None:
    if response.status_code == 200:
        response_200 = ListGroupForumCommentsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListGroupForumCommentsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: str,
    forum_category_id: str,
    post_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> Response[ListGroupForumCommentsResponse]:
    """List Group Forum Comments

     Lists forum comments on a group's forum post. Supports filtering.

    Args:
        group_id (str):
        forum_category_id (str):
        post_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListGroupForumCommentsResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        forum_category_id=forum_category_id,
        post_id=post_id,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: str,
    forum_category_id: str,
    post_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> ListGroupForumCommentsResponse | None:
    """List Group Forum Comments

     Lists forum comments on a group's forum post. Supports filtering.

    Args:
        group_id (str):
        forum_category_id (str):
        post_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListGroupForumCommentsResponse
    """

    return sync_detailed(
        group_id=group_id,
        forum_category_id=forum_category_id,
        post_id=post_id,
        client=client,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    ).parsed


async def asyncio_detailed(
    group_id: str,
    forum_category_id: str,
    post_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> Response[ListGroupForumCommentsResponse]:
    """List Group Forum Comments

     Lists forum comments on a group's forum post. Supports filtering.

    Args:
        group_id (str):
        forum_category_id (str):
        post_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListGroupForumCommentsResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        forum_category_id=forum_category_id,
        post_id=post_id,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: str,
    forum_category_id: str,
    post_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> ListGroupForumCommentsResponse | None:
    """List Group Forum Comments

     Lists forum comments on a group's forum post. Supports filtering.

    Args:
        group_id (str):
        forum_category_id (str):
        post_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListGroupForumCommentsResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            forum_category_id=forum_category_id,
            post_id=post_id,
            client=client,
            max_page_size=max_page_size,
            page_token=page_token,
            filter_=filter_,
        )
    ).parsed
