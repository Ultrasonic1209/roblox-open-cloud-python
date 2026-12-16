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
from ...types import Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1800}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 1800}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 2500}, 'perIpOauth2Override': {'period': 'MINUTE', 'maxInPeriod': 2500}}, 'x-roblox-scopes': [{'name': 'user.inventory-item:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Inventories'}
"""


from ...models.get_v1_users_user_id_items_item_type_item_target_id_is_owned_item_type import (
    GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType,
)


def _get_kwargs(
    user_id: int,
    item_type: GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType,
    item_target_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://inventory.roblox.com/v1/users/{user_id}/items/{item_type}/{item_target_id}/is-owned".format(
            user_id=quote(str(user_id), safe=""),
            item_type=quote(str(item_type), safe=""),
            item_target_id=quote(str(item_target_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | bool | None:
    if response.status_code == 200:
        response_200 = cast(bool, response.json())
        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | bool]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: int,
    item_type: GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType,
    item_target_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | bool]:
    """Gets whether a user owns an item of type itemType with id itemTargetId.

    Args:
        user_id (int):
        item_type (GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType):
        item_target_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | bool]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        item_type=item_type,
        item_target_id=item_target_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: int,
    item_type: GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType,
    item_target_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | bool | None:
    """Gets whether a user owns an item of type itemType with id itemTargetId.

    Args:
        user_id (int):
        item_type (GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType):
        item_target_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | bool
    """

    return sync_detailed(
        user_id=user_id,
        item_type=item_type,
        item_target_id=item_target_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    user_id: int,
    item_type: GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType,
    item_target_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | bool]:
    """Gets whether a user owns an item of type itemType with id itemTargetId.

    Args:
        user_id (int):
        item_type (GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType):
        item_target_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | bool]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        item_type=item_type,
        item_target_id=item_target_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: int,
    item_type: GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType,
    item_target_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | bool | None:
    """Gets whether a user owns an item of type itemType with id itemTargetId.

    Args:
        user_id (int):
        item_type (GetV1UsersUserIdItemsItemTypeItemTargetIdIsOwnedItemType):
        item_target_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | bool
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            item_type=item_type,
            item_target_id=item_target_id,
            client=client,
        )
    ).parsed
