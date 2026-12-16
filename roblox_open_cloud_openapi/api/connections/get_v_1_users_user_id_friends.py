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
{'x-roblox-recommended-alternatives': [{'url': 'https://friends.roblox.com/v1/users/{userId}/friends/find', 'httpMethod': 'GET', 'description': 'Paginated version of the same friends list.', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/friends#friends_get_v1_users__userId__friends_find'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Connections'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.get_v1_users_user_id_friends_user_sort import GetV1UsersUserIdFriendsUserSort
from ...models.roblox_web_web_api_models_api_array_response_roblox_friends_api_models_response_user_response import (
    RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse,
)
from ...types import Unset


def _get_kwargs(
    user_id: int,
    *,
    user_sort: GetV1UsersUserIdFriendsUserSort | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_user_sort: int | Unset = UNSET
    if not isinstance(user_sort, Unset):
        json_user_sort = user_sort.value

    params["userSort"] = json_user_sort

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://friends.roblox.com/v1/users/{user_id}/friends".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse | None:
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse.from_dict(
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
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/friends#friends_get_v1_users__userId__friends"
)
def sync_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    user_sort: GetV1UsersUserIdFriendsUserSort | Unset = UNSET,
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse]:
    """Get list of all friends for the specified user.

    Args:
        user_id (int):
        user_sort (GetV1UsersUserIdFriendsUserSort | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        user_sort=user_sort,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/friends#friends_get_v1_users__userId__friends"
)
def sync(
    user_id: int,
    *,
    client: AuthenticatedClient,
    user_sort: GetV1UsersUserIdFriendsUserSort | Unset = UNSET,
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse | None:
    """Get list of all friends for the specified user.

    Args:
        user_id (int):
        user_sort (GetV1UsersUserIdFriendsUserSort | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        user_sort=user_sort,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/friends#friends_get_v1_users__userId__friends"
)
async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    user_sort: GetV1UsersUserIdFriendsUserSort | Unset = UNSET,
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse]:
    """Get list of all friends for the specified user.

    Args:
        user_id (int):
        user_sort (GetV1UsersUserIdFriendsUserSort | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        user_sort=user_sort,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/friends#friends_get_v1_users__userId__friends"
)
async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient,
    user_sort: GetV1UsersUserIdFriendsUserSort | Unset = UNSET,
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse | None:
    """Get list of all friends for the specified user.

    Args:
        user_id (int):
        user_sort (GetV1UsersUserIdFriendsUserSort | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiArrayResponseRobloxFriendsApiModelsResponseUserResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            user_sort=user_sort,
        )
    ).parsed
