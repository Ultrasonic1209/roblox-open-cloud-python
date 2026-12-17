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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 200}}, 'x-roblox-scopes': [{'name': 'friend:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Connections'}
"""


from ...models.roblox_paging_cursored_paged_result_roblox_friends_api_models_response_friend_response import (
    RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse,
)
from ...types import Unset


def _get_kwargs(
    user_id: int,
    *,
    query: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["query"] = query

    params["cursor"] = cursor

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://friends.roblox.com/v1/users/{user_id}/friends/search".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse | None:
    if response.status_code == 200:
        response_200 = RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    query: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse]:
    """Search for friends by name using a text query.

    Args:
        user_id (int):
        query (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        query=query,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: int,
    *,
    client: AuthenticatedClient,
    query: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse | None:
    """Search for friends by name using a text query.

    Args:
        user_id (int):
        query (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        query=query,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    query: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse]:
    """Search for friends by name using a text query.

    Args:
        user_id (int):
        query (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        query=query,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient,
    query: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
    limit: int | Unset = 20,
) -> Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse | None:
    """Search for friends by name using a text query.

    Args:
        user_id (int):
        query (str | Unset):
        cursor (str | Unset):
        limit (int | Unset):  Default: 20.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxPagingCursoredPagedResultRobloxFriendsApiModelsResponseFriendResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            query=query,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
