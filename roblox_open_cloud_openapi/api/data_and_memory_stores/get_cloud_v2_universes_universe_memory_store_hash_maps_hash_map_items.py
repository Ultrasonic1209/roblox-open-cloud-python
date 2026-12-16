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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000000}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'memory-store.hash-map:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Data and memory stores'}
"""


from ...models.list_memory_store_hash_map_items_response import ListMemoryStoreHashMapItemsResponse
from ...types import Unset


def _get_kwargs(
    universe: int,
    hash_map: str,
    *,
    max_page_size: int | Unset = 1,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["maxPageSize"] = max_page_size

    params["pageToken"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/universes/{universe}/memory-store/hash-maps/{hash_map}/items".format(
            universe=quote(str(universe), safe=""),
            hash_map=quote(str(hash_map), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListMemoryStoreHashMapItemsResponse | None:
    if response.status_code == 200:
        response_200 = ListMemoryStoreHashMapItemsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListMemoryStoreHashMapItemsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe: int,
    hash_map: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = 1,
    page_token: str | Unset = UNSET,
) -> Response[ListMemoryStoreHashMapItemsResponse]:
    """List Keys

     Lists the keys in the map with pagination. Each returned item has only `path` and `id`; use
    Batch Get Memory Store Hash Map Items to fetch values.

    A page can be empty while `nextPageToken` is still set, so keep paging until `nextPageToken` is
    omitted. Listing isn't a point-in-time snapshot and can return the same key more than once, so
    de-duplicate keys on the client.

    Each page scans up to 5 partitions of the map and costs one request unit per partition scanned.

    See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-
    map#read-an-entire-hash-map) for an example that reads every item.

    Args:
        universe (int):
        hash_map (str):
        max_page_size (int | Unset):  Default: 1.
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListMemoryStoreHashMapItemsResponse]
    """

    kwargs = _get_kwargs(
        universe=universe,
        hash_map=hash_map,
        max_page_size=max_page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe: int,
    hash_map: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = 1,
    page_token: str | Unset = UNSET,
) -> ListMemoryStoreHashMapItemsResponse | None:
    """List Keys

     Lists the keys in the map with pagination. Each returned item has only `path` and `id`; use
    Batch Get Memory Store Hash Map Items to fetch values.

    A page can be empty while `nextPageToken` is still set, so keep paging until `nextPageToken` is
    omitted. Listing isn't a point-in-time snapshot and can return the same key more than once, so
    de-duplicate keys on the client.

    Each page scans up to 5 partitions of the map and costs one request unit per partition scanned.

    See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-
    map#read-an-entire-hash-map) for an example that reads every item.

    Args:
        universe (int):
        hash_map (str):
        max_page_size (int | Unset):  Default: 1.
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListMemoryStoreHashMapItemsResponse
    """

    return sync_detailed(
        universe=universe,
        hash_map=hash_map,
        client=client,
        max_page_size=max_page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    universe: int,
    hash_map: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = 1,
    page_token: str | Unset = UNSET,
) -> Response[ListMemoryStoreHashMapItemsResponse]:
    """List Keys

     Lists the keys in the map with pagination. Each returned item has only `path` and `id`; use
    Batch Get Memory Store Hash Map Items to fetch values.

    A page can be empty while `nextPageToken` is still set, so keep paging until `nextPageToken` is
    omitted. Listing isn't a point-in-time snapshot and can return the same key more than once, so
    de-duplicate keys on the client.

    Each page scans up to 5 partitions of the map and costs one request unit per partition scanned.

    See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-
    map#read-an-entire-hash-map) for an example that reads every item.

    Args:
        universe (int):
        hash_map (str):
        max_page_size (int | Unset):  Default: 1.
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListMemoryStoreHashMapItemsResponse]
    """

    kwargs = _get_kwargs(
        universe=universe,
        hash_map=hash_map,
        max_page_size=max_page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe: int,
    hash_map: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = 1,
    page_token: str | Unset = UNSET,
) -> ListMemoryStoreHashMapItemsResponse | None:
    """List Keys

     Lists the keys in the map with pagination. Each returned item has only `path` and `id`; use
    Batch Get Memory Store Hash Map Items to fetch values.

    A page can be empty while `nextPageToken` is still set, so keep paging until `nextPageToken` is
    omitted. Listing isn't a point-in-time snapshot and can return the same key more than once, so
    de-duplicate keys on the client.

    Each page scans up to 5 partitions of the map and costs one request unit per partition scanned.

    See the [Open Cloud hash maps guide](https://create.roblox.com/docs/cloud/guides/memory-stores/hash-
    map#read-an-entire-hash-map) for an example that reads every item.

    Args:
        universe (int):
        hash_map (str):
        max_page_size (int | Unset):  Default: 1.
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListMemoryStoreHashMapItemsResponse
    """

    return (
        await asyncio_detailed(
            universe=universe,
            hash_map=hash_map,
            client=client,
            max_page_size=max_page_size,
            page_token=page_token,
        )
    ).parsed
