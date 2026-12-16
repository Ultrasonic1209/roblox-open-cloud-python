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
{'x-roblox-scopes': [{'name': 'user.inventory-item:read', 'description': "Required to read the target user's own private inventory; not required for public inventories."}], 'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 20}}, 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Inventories', 'x-roblox-alternative-for': [{'httpMethod': 'GET', 'path': '/v1/users/{userId}/badges', 'hostname': 'badges.roblox.com'}, {'httpMethod': 'GET', 'path': '/v1/users/{userId}/badges/{badgeId}/awarded-date', 'hostname': 'badges.roblox.com'}, {'httpMethod': 'GET', 'path': '/v1/users/{userId}/badges/awarded-dates', 'hostname': 'badges.roblox.com'}, {'httpMethod': 'GET', 'path': '/v3/users/{userId}/badges', 'hostname': 'badges.roblox.com'}, {'httpMethod': 'GET', 'path': '/v3/users/{userId}/badges/{badgeId}/awarded-date', 'hostname': 'badges.roblox.com'}, {'httpMethod': 'GET', 'path': '/v3/users/{userId}/badges/awarded-dates', 'hostname': 'badges.roblox.com'}, {'httpMethod': 'GET', 'path': '/v1/users/{userId}/can-view-inventory', 'hostname': 'inventory.roblox.com'}, {'httpMethod': 'GET', 'path': '/v1/users/{userId}/items/{itemType}/{itemTargetId}', 'hostname': 'inventory.roblox.com'}, {'httpMethod': 'GET', 'path': '/v2/users/{userId}/inventory', 'hostname': 'inventory.roblox.com'}, {'httpMethod': 'GET', 'path': '/v2/users/{userId}/inventory/{assetTypeId}', 'hostname': 'inventory.roblox.com'}]}
"""


from ...models.list_inventory_items_response import ListInventoryItemsResponse
from ...types import Unset


def _get_kwargs(
    user_id: str,
    *,
    max_page_size: int | Unset = 10,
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
        "url": "/cloud/v2/users/{user_id}/inventory-items".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListInventoryItemsResponse | None:
    if response.status_code == 200:
        response_200 = ListInventoryItemsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListInventoryItemsResponse]:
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
    max_page_size: int | Unset = 10,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> Response[ListInventoryItemsResponse]:
    """List Inventory Items

     List the inventory items in a user's inventory.

    Only items the user owns are listed. Assets owned by a group the user belongs to aren't included.
    `DECAL` items are decal IDs. Texture properties such as `Decal.Texture` need the decal's image ID.

    The inventory items returned depend on the target user’s choice under
    **Settings > Privacy > Who can see my inventory?**:
    * If the user granted inventory visibility to "Everyone," then any API key
    or OAuth2 token can be used to view the target’s inventory, no matter what
    scopes it has or who created it.
    * If the user has not granted inventory visibility to "Everyone":
      * Their inventory can still be viewed with an API key created by the
      target user with **Inventory: Read** permission.
      * Their inventory can still be viewed with an OAuth2 token if the target
      user authorizes an app requesting permissions for the
      `user.inventory-item:read` scope.

    Args:
        user_id (str):
        max_page_size (int | Unset):  Default: 10.
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListInventoryItemsResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = 10,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> ListInventoryItemsResponse | None:
    """List Inventory Items

     List the inventory items in a user's inventory.

    Only items the user owns are listed. Assets owned by a group the user belongs to aren't included.
    `DECAL` items are decal IDs. Texture properties such as `Decal.Texture` need the decal's image ID.

    The inventory items returned depend on the target user’s choice under
    **Settings > Privacy > Who can see my inventory?**:
    * If the user granted inventory visibility to "Everyone," then any API key
    or OAuth2 token can be used to view the target’s inventory, no matter what
    scopes it has or who created it.
    * If the user has not granted inventory visibility to "Everyone":
      * Their inventory can still be viewed with an API key created by the
      target user with **Inventory: Read** permission.
      * Their inventory can still be viewed with an OAuth2 token if the target
      user authorizes an app requesting permissions for the
      `user.inventory-item:read` scope.

    Args:
        user_id (str):
        max_page_size (int | Unset):  Default: 10.
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListInventoryItemsResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    ).parsed


async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = 10,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> Response[ListInventoryItemsResponse]:
    """List Inventory Items

     List the inventory items in a user's inventory.

    Only items the user owns are listed. Assets owned by a group the user belongs to aren't included.
    `DECAL` items are decal IDs. Texture properties such as `Decal.Texture` need the decal's image ID.

    The inventory items returned depend on the target user’s choice under
    **Settings > Privacy > Who can see my inventory?**:
    * If the user granted inventory visibility to "Everyone," then any API key
    or OAuth2 token can be used to view the target’s inventory, no matter what
    scopes it has or who created it.
    * If the user has not granted inventory visibility to "Everyone":
      * Their inventory can still be viewed with an API key created by the
      target user with **Inventory: Read** permission.
      * Their inventory can still be viewed with an OAuth2 token if the target
      user authorizes an app requesting permissions for the
      `user.inventory-item:read` scope.

    Args:
        user_id (str):
        max_page_size (int | Unset):  Default: 10.
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListInventoryItemsResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = 10,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> ListInventoryItemsResponse | None:
    """List Inventory Items

     List the inventory items in a user's inventory.

    Only items the user owns are listed. Assets owned by a group the user belongs to aren't included.
    `DECAL` items are decal IDs. Texture properties such as `Decal.Texture` need the decal's image ID.

    The inventory items returned depend on the target user’s choice under
    **Settings > Privacy > Who can see my inventory?**:
    * If the user granted inventory visibility to "Everyone," then any API key
    or OAuth2 token can be used to view the target’s inventory, no matter what
    scopes it has or who created it.
    * If the user has not granted inventory visibility to "Everyone":
      * Their inventory can still be viewed with an API key created by the
      target user with **Inventory: Read** permission.
      * Their inventory can still be viewed with an OAuth2 token if the target
      user authorizes an app requesting permissions for the
      `user.inventory-item:read` scope.

    Args:
        user_id (str):
        max_page_size (int | Unset):  Default: 10.
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListInventoryItemsResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            max_page_size=max_page_size,
            page_token=page_token,
            filter_=filter_,
        )
    ).parsed
