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


from ...client import AuthenticatedClient, Client
from ...types import Response

"""
{'x-roblox-rate-limits': {'description': 'Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).', 'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000000}}, 'x-roblox-stability': 'BETA', 'x-roblox-scopes': [{'name': 'universe-datastores.control:delete', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Data and memory stores'}
"""


from ...models.data_stores_data_store import DataStoresDataStore
from ...models.data_stores_google_rpc_status import DataStoresGoogleRpcStatus


def _get_kwargs(
    universe_id: str,
    data_store_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/cloud/v2/universes/{universe_id}/data-stores/{data_store_id}".format(
            universe_id=quote(str(universe_id), safe=""),
            data_store_id=quote(str(data_store_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DataStoresDataStore | DataStoresGoogleRpcStatus:
    if response.status_code == 200:
        response_200 = DataStoresDataStore.from_dict(response.json())

        return response_200

    response_default = DataStoresGoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DataStoresDataStore | DataStoresGoogleRpcStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: str,
    data_store_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DataStoresDataStore | DataStoresGoogleRpcStatus]:
    """Delete Data Store

     Schedules the specified data store for permanent deletion.

    This operation assigns the data store an expiry time 30 days in the future,
    at which point permanent deletion begins. To cancel, use the
    `UndeleteDataStore` operation before the data store's expiry time.

    Permanent deletion consists of deleting all of the entries in the data
    store and then the data store resource itself. The data store is no longer
    returned by the `ListDataStores` Open Cloud endpoint or
    `ListDataStoresAsync` Luau API, and you can reuse the data store's name.

    The duration of the permanent deletion process depends on the number of
    entries in the data store. However, you can expect a data store with 1
    million or fewer entries to be permanently deleted within 3 days.

    Data stores scheduled for permanent deletion are returned by the
    `ListDataStores` Open Cloud endpoint when the query parameter `showDeleted`
    is set to `true`. In the return value, each data store will have a
    `DELETED` state and an `expireTime` field.

    Data stores scheduled for permanent deletion are immediately made
    inaccessible, meaning attempts to read or write to their entries will fail.

    Note: Due to caching in the backend service, attempts to read from or write
    to entries in these data stores can continue to succeed for a limited time
    after the deletion:
    * `GetDataStoreEntry`: can succeed for up to 24 hours.
    * All other endpoints: can succeed for several minutes.

    If the data store is already in a `DELETED` state, this operation is a
    no-op, and the data store is returned as-is.

    Args:
        universe_id (str):
        data_store_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoresDataStore | DataStoresGoogleRpcStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        data_store_id=data_store_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    data_store_id: str,
    *,
    client: AuthenticatedClient,
) -> DataStoresDataStore | DataStoresGoogleRpcStatus | None:
    """Delete Data Store

     Schedules the specified data store for permanent deletion.

    This operation assigns the data store an expiry time 30 days in the future,
    at which point permanent deletion begins. To cancel, use the
    `UndeleteDataStore` operation before the data store's expiry time.

    Permanent deletion consists of deleting all of the entries in the data
    store and then the data store resource itself. The data store is no longer
    returned by the `ListDataStores` Open Cloud endpoint or
    `ListDataStoresAsync` Luau API, and you can reuse the data store's name.

    The duration of the permanent deletion process depends on the number of
    entries in the data store. However, you can expect a data store with 1
    million or fewer entries to be permanently deleted within 3 days.

    Data stores scheduled for permanent deletion are returned by the
    `ListDataStores` Open Cloud endpoint when the query parameter `showDeleted`
    is set to `true`. In the return value, each data store will have a
    `DELETED` state and an `expireTime` field.

    Data stores scheduled for permanent deletion are immediately made
    inaccessible, meaning attempts to read or write to their entries will fail.

    Note: Due to caching in the backend service, attempts to read from or write
    to entries in these data stores can continue to succeed for a limited time
    after the deletion:
    * `GetDataStoreEntry`: can succeed for up to 24 hours.
    * All other endpoints: can succeed for several minutes.

    If the data store is already in a `DELETED` state, this operation is a
    no-op, and the data store is returned as-is.

    Args:
        universe_id (str):
        data_store_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoresDataStore | DataStoresGoogleRpcStatus
    """

    return sync_detailed(
        universe_id=universe_id,
        data_store_id=data_store_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    data_store_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DataStoresDataStore | DataStoresGoogleRpcStatus]:
    """Delete Data Store

     Schedules the specified data store for permanent deletion.

    This operation assigns the data store an expiry time 30 days in the future,
    at which point permanent deletion begins. To cancel, use the
    `UndeleteDataStore` operation before the data store's expiry time.

    Permanent deletion consists of deleting all of the entries in the data
    store and then the data store resource itself. The data store is no longer
    returned by the `ListDataStores` Open Cloud endpoint or
    `ListDataStoresAsync` Luau API, and you can reuse the data store's name.

    The duration of the permanent deletion process depends on the number of
    entries in the data store. However, you can expect a data store with 1
    million or fewer entries to be permanently deleted within 3 days.

    Data stores scheduled for permanent deletion are returned by the
    `ListDataStores` Open Cloud endpoint when the query parameter `showDeleted`
    is set to `true`. In the return value, each data store will have a
    `DELETED` state and an `expireTime` field.

    Data stores scheduled for permanent deletion are immediately made
    inaccessible, meaning attempts to read or write to their entries will fail.

    Note: Due to caching in the backend service, attempts to read from or write
    to entries in these data stores can continue to succeed for a limited time
    after the deletion:
    * `GetDataStoreEntry`: can succeed for up to 24 hours.
    * All other endpoints: can succeed for several minutes.

    If the data store is already in a `DELETED` state, this operation is a
    no-op, and the data store is returned as-is.

    Args:
        universe_id (str):
        data_store_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoresDataStore | DataStoresGoogleRpcStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        data_store_id=data_store_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    data_store_id: str,
    *,
    client: AuthenticatedClient,
) -> DataStoresDataStore | DataStoresGoogleRpcStatus | None:
    """Delete Data Store

     Schedules the specified data store for permanent deletion.

    This operation assigns the data store an expiry time 30 days in the future,
    at which point permanent deletion begins. To cancel, use the
    `UndeleteDataStore` operation before the data store's expiry time.

    Permanent deletion consists of deleting all of the entries in the data
    store and then the data store resource itself. The data store is no longer
    returned by the `ListDataStores` Open Cloud endpoint or
    `ListDataStoresAsync` Luau API, and you can reuse the data store's name.

    The duration of the permanent deletion process depends on the number of
    entries in the data store. However, you can expect a data store with 1
    million or fewer entries to be permanently deleted within 3 days.

    Data stores scheduled for permanent deletion are returned by the
    `ListDataStores` Open Cloud endpoint when the query parameter `showDeleted`
    is set to `true`. In the return value, each data store will have a
    `DELETED` state and an `expireTime` field.

    Data stores scheduled for permanent deletion are immediately made
    inaccessible, meaning attempts to read or write to their entries will fail.

    Note: Due to caching in the backend service, attempts to read from or write
    to entries in these data stores can continue to succeed for a limited time
    after the deletion:
    * `GetDataStoreEntry`: can succeed for up to 24 hours.
    * All other endpoints: can succeed for several minutes.

    If the data store is already in a `DELETED` state, this operation is a
    no-op, and the data store is returned as-is.

    Args:
        universe_id (str):
        data_store_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoresDataStore | DataStoresGoogleRpcStatus
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            data_store_id=data_store_id,
            client=client,
        )
    ).parsed
