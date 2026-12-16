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
from ...types import UNSET, Response

"""
{'x-roblox-scopes': [{'name': 'universe-datastores.objects:update', 'description': 'Required for the data store.'}, {'name': 'universe-datastores.control:create', 'description': "Also required when the data store doesn't exist yet and `allowMissing` creates it."}], 'x-roblox-rate-limits': {'description': 'Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).', 'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000000}}, 'x-roblox-stability': 'STABLE', 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Data and memory stores', 'x-roblox-alternative-for': [{'httpMethod': 'POST', 'path': '/datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry', 'hostname': 'apis.roblox.com'}]}
"""


from ...models.data_store_entry import DataStoreEntry
from ...models.data_stores_google_rpc_status import DataStoresGoogleRpcStatus
from ...types import Unset


def _get_kwargs(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
    *,
    body: DataStoreEntry,
    allow_missing: bool | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["allowMissing"] = allow_missing

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/cloud/v2/universes/{universe_id}/data-stores/{data_store_id}/scopes/{scope_id}/entries/{entry_id}".format(
            universe_id=quote(str(universe_id), safe=""),
            data_store_id=quote(str(data_store_id), safe=""),
            scope_id=quote(str(scope_id), safe=""),
            entry_id=quote(str(entry_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DataStoreEntry | DataStoresGoogleRpcStatus:
    if response.status_code == 200:
        response_200 = DataStoreEntry.from_dict(response.json())

        return response_200

    response_default = DataStoresGoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DataStoreEntry | DataStoresGoogleRpcStatus]:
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
    body: DataStoreEntry,
    allow_missing: bool | Unset = UNSET,
) -> Response[DataStoreEntry | DataStoresGoogleRpcStatus]:
    """Update Data Store Entry

     Updates the value, attributes, and users of an entry.

    Updating specific revisions of the entry is **unsupported**. If you specify
    a revision ID in the path and `allow_missing` is `true`, the update request
    will instead create a new entry with the `@<revisionId>` suffix as part of
    the key.

    Partial update is **unsupported**. If attributes or users are not
    provided when updating the value, they will be cleared. Value must always
    be provided when updating an entry.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):
        allow_missing (bool | Unset):
        body (DataStoreEntry): A key-value entry in a data store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreEntry | DataStoresGoogleRpcStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        data_store_id=data_store_id,
        scope_id=scope_id,
        entry_id=entry_id,
        body=body,
        allow_missing=allow_missing,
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
    body: DataStoreEntry,
    allow_missing: bool | Unset = UNSET,
) -> DataStoreEntry | DataStoresGoogleRpcStatus | None:
    """Update Data Store Entry

     Updates the value, attributes, and users of an entry.

    Updating specific revisions of the entry is **unsupported**. If you specify
    a revision ID in the path and `allow_missing` is `true`, the update request
    will instead create a new entry with the `@<revisionId>` suffix as part of
    the key.

    Partial update is **unsupported**. If attributes or users are not
    provided when updating the value, they will be cleared. Value must always
    be provided when updating an entry.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):
        allow_missing (bool | Unset):
        body (DataStoreEntry): A key-value entry in a data store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreEntry | DataStoresGoogleRpcStatus
    """

    return sync_detailed(
        universe_id=universe_id,
        data_store_id=data_store_id,
        scope_id=scope_id,
        entry_id=entry_id,
        client=client,
        body=body,
        allow_missing=allow_missing,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
    *,
    client: AuthenticatedClient,
    body: DataStoreEntry,
    allow_missing: bool | Unset = UNSET,
) -> Response[DataStoreEntry | DataStoresGoogleRpcStatus]:
    """Update Data Store Entry

     Updates the value, attributes, and users of an entry.

    Updating specific revisions of the entry is **unsupported**. If you specify
    a revision ID in the path and `allow_missing` is `true`, the update request
    will instead create a new entry with the `@<revisionId>` suffix as part of
    the key.

    Partial update is **unsupported**. If attributes or users are not
    provided when updating the value, they will be cleared. Value must always
    be provided when updating an entry.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):
        allow_missing (bool | Unset):
        body (DataStoreEntry): A key-value entry in a data store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoreEntry | DataStoresGoogleRpcStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        data_store_id=data_store_id,
        scope_id=scope_id,
        entry_id=entry_id,
        body=body,
        allow_missing=allow_missing,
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
    body: DataStoreEntry,
    allow_missing: bool | Unset = UNSET,
) -> DataStoreEntry | DataStoresGoogleRpcStatus | None:
    """Update Data Store Entry

     Updates the value, attributes, and users of an entry.

    Updating specific revisions of the entry is **unsupported**. If you specify
    a revision ID in the path and `allow_missing` is `true`, the update request
    will instead create a new entry with the `@<revisionId>` suffix as part of
    the key.

    Partial update is **unsupported**. If attributes or users are not
    provided when updating the value, they will be cleared. Value must always
    be provided when updating an entry.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):
        allow_missing (bool | Unset):
        body (DataStoreEntry): A key-value entry in a data store.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoreEntry | DataStoresGoogleRpcStatus
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            data_store_id=data_store_id,
            scope_id=scope_id,
            entry_id=entry_id,
            client=client,
            body=body,
            allow_missing=allow_missing,
        )
    ).parsed
