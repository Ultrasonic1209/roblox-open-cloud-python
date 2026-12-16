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
{'x-roblox-scopes': [{'name': 'universe-datastores.objects:read', 'description': 'Required for the data store.'}, {'name': 'universe-datastores.versions:read', 'description': 'Also required for the data store when the entry ID ends in `@<revisionId>`.'}], 'x-roblox-rate-limits': {'description': 'Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).', 'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000000}}, 'x-roblox-stability': 'STABLE', 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Data and memory stores', 'x-roblox-alternative-for': [{'httpMethod': 'GET', 'path': '/datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry', 'hostname': 'apis.roblox.com'}, {'httpMethod': 'GET', 'path': '/datastores/v1/universes/{universeId}/standard-datastores/datastore/entries/entry/versions/version', 'hostname': 'apis.roblox.com'}]}
"""


from ...models.data_store_entry import DataStoreEntry
from ...models.data_stores_google_rpc_status import DataStoresGoogleRpcStatus


def _get_kwargs(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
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
) -> Response[DataStoreEntry | DataStoresGoogleRpcStatus]:
    """Get Data Store Entry

     Gets the specified entry.

    To get the entry at a specific revision, add `@<revisionId>` to the end of
    the path.

    For example, to get `my-entry` at the revision ID
    `08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my-
    entry@08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`.

    If your entry ID contains one or more `@` characters, and you want to get
    the latest version rather than at any specific revision, append the special
    revision ID `@latest` to the end of the path. Otherwise, the segment of the
    entry ID after the last `@` will be interpreted as a revision ID.

    For example, to get the latest revision of `my-entry`, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my@entry@latest`.

    To get the entry that was current at a specific time, add
    `@latest:<timestamp>` to the end of the path, where `<timestamp>` is
    RFC-3339 formatted. The given timestamp must be after
    the Unix epoch (1/1/1970) and not more than ten minutes in the future.

    For example, to get the revision of `my-entry` that was current on
    12/2/2024 at 06:00 UTC, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@latest:2024-12-02T06:00:00Z`.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):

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
) -> DataStoreEntry | DataStoresGoogleRpcStatus | None:
    """Get Data Store Entry

     Gets the specified entry.

    To get the entry at a specific revision, add `@<revisionId>` to the end of
    the path.

    For example, to get `my-entry` at the revision ID
    `08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my-
    entry@08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`.

    If your entry ID contains one or more `@` characters, and you want to get
    the latest version rather than at any specific revision, append the special
    revision ID `@latest` to the end of the path. Otherwise, the segment of the
    entry ID after the last `@` will be interpreted as a revision ID.

    For example, to get the latest revision of `my-entry`, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my@entry@latest`.

    To get the entry that was current at a specific time, add
    `@latest:<timestamp>` to the end of the path, where `<timestamp>` is
    RFC-3339 formatted. The given timestamp must be after
    the Unix epoch (1/1/1970) and not more than ten minutes in the future.

    For example, to get the revision of `my-entry` that was current on
    12/2/2024 at 06:00 UTC, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@latest:2024-12-02T06:00:00Z`.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):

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
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    data_store_id: str,
    scope_id: str,
    entry_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DataStoreEntry | DataStoresGoogleRpcStatus]:
    """Get Data Store Entry

     Gets the specified entry.

    To get the entry at a specific revision, add `@<revisionId>` to the end of
    the path.

    For example, to get `my-entry` at the revision ID
    `08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my-
    entry@08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`.

    If your entry ID contains one or more `@` characters, and you want to get
    the latest version rather than at any specific revision, append the special
    revision ID `@latest` to the end of the path. Otherwise, the segment of the
    entry ID after the last `@` will be interpreted as a revision ID.

    For example, to get the latest revision of `my-entry`, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my@entry@latest`.

    To get the entry that was current at a specific time, add
    `@latest:<timestamp>` to the end of the path, where `<timestamp>` is
    RFC-3339 formatted. The given timestamp must be after
    the Unix epoch (1/1/1970) and not more than ten minutes in the future.

    For example, to get the revision of `my-entry` that was current on
    12/2/2024 at 06:00 UTC, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@latest:2024-12-02T06:00:00Z`.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):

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
) -> DataStoreEntry | DataStoresGoogleRpcStatus | None:
    """Get Data Store Entry

     Gets the specified entry.

    To get the entry at a specific revision, add `@<revisionId>` to the end of
    the path.

    For example, to get `my-entry` at the revision ID
    `08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my-
    entry@08DC3D3F43F9FCC1.0000000001.08DC3D3F43F9FCC1.01`.

    If your entry ID contains one or more `@` characters, and you want to get
    the latest version rather than at any specific revision, append the special
    revision ID `@latest` to the end of the path. Otherwise, the segment of the
    entry ID after the last `@` will be interpreted as a revision ID.

    For example, to get the latest revision of `my-entry`, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my@entry@latest`.

    To get the entry that was current at a specific time, add
    `@latest:<timestamp>` to the end of the path, where `<timestamp>` is
    RFC-3339 formatted. The given timestamp must be after
    the Unix epoch (1/1/1970) and not more than ten minutes in the future.

    For example, to get the revision of `my-entry` that was current on
    12/2/2024 at 06:00 UTC, use the path
    `/cloud/v2/universes/1234/data-stores/5678/entries/my-entry@latest:2024-12-02T06:00:00Z`.

    Args:
        universe_id (str):
        data_store_id (str):
        scope_id (str):
        entry_id (str):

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
        )
    ).parsed
