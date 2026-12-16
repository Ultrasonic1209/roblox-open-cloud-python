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
{'x-roblox-scopes': [{'name': 'universe-datastores.objects:delete', 'description': 'Required for the data store.'}], 'x-roblox-rate-limits': {'description': 'Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).', 'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000000}}, 'x-roblox-stability': 'STABLE', 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Data and memory stores', 'x-roblox-alternative-for': [{'httpMethod': 'DELETE', 'path': '/datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry', 'hostname': 'apis.roblox.com'}]}
"""


from ...models.data_stores_google_rpc_status import DataStoresGoogleRpcStatus
from ...models.google_protobuf_well_known_types_empty import GoogleProtobufWellKnownTypesEmpty


def _get_kwargs(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}".format(
            universe_id=quote(str(universe_id), safe=""),
            data_store_id=quote(str(data_store_id), safe=""),
            scope_id=quote(str(scope_id), safe=""),
            entry_id=quote(str(entry_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty:
    if response.status_code == 200:
        response_200 = GoogleProtobufWellKnownTypesEmpty.from_dict(response.json())

        return response_200

    response_default = DataStoresGoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty]:
    """Delete Data Store Entry

     Marks the specified entry for deletion.

    Entries are not be deleted immediately; instead, the `state` field will
    be set to `DELETED`. Permanent deletion occurs after 30 days.

    On success, returns 200 OK. If the entry doesn't exist, returns
    404 Not Found.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        data_store_id=data_store_id,
        scope_id=scope_id,
        entry_id=entry_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
    *,
    client: AuthenticatedClient,
) -> DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty | None:
    """Delete Data Store Entry

     Marks the specified entry for deletion.

    Entries are not be deleted immediately; instead, the `state` field will
    be set to `DELETED`. Permanent deletion occurs after 30 days.

    On success, returns 200 OK. If the entry doesn't exist, returns
    404 Not Found.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty
    """

    return sync_detailed(
        universe_id=universe_id,
        data_store_id=data_store_id,
        scope_id=scope_id,
        entry_id=entry_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty]:
    """Delete Data Store Entry

     Marks the specified entry for deletion.

    Entries are not be deleted immediately; instead, the `state` field will
    be set to `DELETED`. Permanent deletion occurs after 30 days.

    On success, returns 200 OK. If the entry doesn't exist, returns
    404 Not Found.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        data_store_id=data_store_id,
        scope_id=scope_id,
        entry_id=entry_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
    *,
    client: AuthenticatedClient,
) -> DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty | None:
    """Delete Data Store Entry

     Marks the specified entry for deletion.

    Entries are not be deleted immediately; instead, the `state` field will
    be set to `DELETED`. Permanent deletion occurs after 30 days.

    On success, returns 200 OK. If the entry doesn't exist, returns
    404 Not Found.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoresGoogleRpcStatus | GoogleProtobufWellKnownTypesEmpty
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            data_store_id=data_store_id,
            scope_id=scope_id,
            entry_id=entry_id,
            client=client,
        )
    ).parsed
