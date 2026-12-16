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
{'x-roblox-rate-limits': {'description': 'Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).', 'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000000}}, 'x-roblox-stability': 'BETA', 'x-roblox-scopes': [{'name': 'universe-datastores.control:delete', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Data and memory stores'}
"""


from ...models.data_stores_data_store import DataStoresDataStore
from ...models.data_stores_google_rpc_status import DataStoresGoogleRpcStatus
from ...models.undelete_data_store_request import UndeleteDataStoreRequest


def _get_kwargs(
    universe_id: str,
    data_store_id: str,
    *,
    body: UndeleteDataStoreRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/cloud/v2/universes/{universe_id}/data-stores/{data_store_id}:undelete".format(
            universe_id=quote(str(universe_id), safe=""),
            data_store_id=quote(str(data_store_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    body: UndeleteDataStoreRequest,
) -> Response[DataStoresDataStore | DataStoresGoogleRpcStatus]:
    """Undelete Data Store

     Restore the data store

    Args:
        universe_id (str):
        data_store_id (str):
        body (UndeleteDataStoreRequest): Restore the data store

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoresDataStore | DataStoresGoogleRpcStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        data_store_id=data_store_id,
        body=body,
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
    body: UndeleteDataStoreRequest,
) -> DataStoresDataStore | DataStoresGoogleRpcStatus | None:
    """Undelete Data Store

     Restore the data store

    Args:
        universe_id (str):
        data_store_id (str):
        body (UndeleteDataStoreRequest): Restore the data store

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
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    data_store_id: str,
    *,
    client: AuthenticatedClient,
    body: UndeleteDataStoreRequest,
) -> Response[DataStoresDataStore | DataStoresGoogleRpcStatus]:
    """Undelete Data Store

     Restore the data store

    Args:
        universe_id (str):
        data_store_id (str):
        body (UndeleteDataStoreRequest): Restore the data store

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoresDataStore | DataStoresGoogleRpcStatus]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        data_store_id=data_store_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    data_store_id: str,
    *,
    client: AuthenticatedClient,
    body: UndeleteDataStoreRequest,
) -> DataStoresDataStore | DataStoresGoogleRpcStatus | None:
    """Undelete Data Store

     Restore the data store

    Args:
        universe_id (str):
        data_store_id (str):
        body (UndeleteDataStoreRequest): Restore the data store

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
            body=body,
        )
    ).parsed
