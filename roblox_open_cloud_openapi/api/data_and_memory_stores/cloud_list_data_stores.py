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
{'x-roblox-rate-limits': {'description': 'Data stores requests are subject to additional throttling limits described in the [Open Cloud guide for data stores](https://create.roblox.com/docs/cloud/guides/data-stores/throttling).', 'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000000}}, 'x-roblox-stability': 'STABLE', 'x-roblox-scopes': [{'name': 'universe-datastores.control:list', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Data and memory stores', 'x-roblox-alternative-for': [{'httpMethod': 'GET', 'path': '/datastores/v1/universes/{universeId}/standard-datastores', 'hostname': 'apis.roblox.com'}]}
"""


from ...models.data_stores_google_rpc_status import DataStoresGoogleRpcStatus
from ...models.list_data_stores_response import ListDataStoresResponse
from ...types import Unset


def _get_kwargs(
    universe_id: str,
    *,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    show_deleted: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["maxPageSize"] = max_page_size

    params["pageToken"] = page_token

    params["filter"] = filter_

    params["showDeleted"] = show_deleted

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/universes/{universe_id}/data-stores".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DataStoresGoogleRpcStatus | ListDataStoresResponse:
    if response.status_code == 200:
        response_200 = ListDataStoresResponse.from_dict(response.json())

        return response_200

    response_default = DataStoresGoogleRpcStatus.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DataStoresGoogleRpcStatus | ListDataStoresResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    show_deleted: bool | Unset = UNSET,
) -> Response[DataStoresGoogleRpcStatus | ListDataStoresResponse]:
    """List Data Stores

     Returns a list of data stores.

    Data stores scheduled for permanent deletion are omitted from the results
    by default (or when `showDeleted` is set to `false`). When this is the
    case, the operation will check up to 512 data stores. If all checked data
    stores are deleted, it will return an empty list with a page token to
    continue iteration.

    Args:
        universe_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):
        show_deleted (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoresGoogleRpcStatus | ListDataStoresResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
        show_deleted=show_deleted,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    show_deleted: bool | Unset = UNSET,
) -> DataStoresGoogleRpcStatus | ListDataStoresResponse | None:
    """List Data Stores

     Returns a list of data stores.

    Data stores scheduled for permanent deletion are omitted from the results
    by default (or when `showDeleted` is set to `false`). When this is the
    case, the operation will check up to 512 data stores. If all checked data
    stores are deleted, it will return an empty list with a page token to
    continue iteration.

    Args:
        universe_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):
        show_deleted (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoresGoogleRpcStatus | ListDataStoresResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
        show_deleted=show_deleted,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    show_deleted: bool | Unset = UNSET,
) -> Response[DataStoresGoogleRpcStatus | ListDataStoresResponse]:
    """List Data Stores

     Returns a list of data stores.

    Data stores scheduled for permanent deletion are omitted from the results
    by default (or when `showDeleted` is set to `false`). When this is the
    case, the operation will check up to 512 data stores. If all checked data
    stores are deleted, it will return an empty list with a page token to
    continue iteration.

    Args:
        universe_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):
        show_deleted (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DataStoresGoogleRpcStatus | ListDataStoresResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
        show_deleted=show_deleted,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
    show_deleted: bool | Unset = UNSET,
) -> DataStoresGoogleRpcStatus | ListDataStoresResponse | None:
    """List Data Stores

     Returns a list of data stores.

    Data stores scheduled for permanent deletion are omitted from the results
    by default (or when `showDeleted` is set to `false`). When this is the
    case, the operation will check up to 512 data stores. If all checked data
    stores are deleted, it will return an empty list with a page token to
    continue iteration.

    Args:
        universe_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):
        show_deleted (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DataStoresGoogleRpcStatus | ListDataStoresResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            max_page_size=max_page_size,
            page_token=page_token,
            filter_=filter_,
            show_deleted=show_deleted,
        )
    ).parsed
