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
{'x-roblox-cloud-api-operation-name': 'Increment', 'x-roblox-stability': 'BETA', 'x-roblox-scopes': [{'name': 'universe.ordered-data-store.scope.entry:write'}], 'x-roblox-cloud-api-operation-code-samples': [{'language': 'curl', 'script': 'curl --location \'https://apis.roblox.com/ordered-data-stores/v1/universes/<universeId>/orderedDataStores/<orderedDataStore>/scopes/<scope>/entries/<entry>:increment\' \\\n--header \'x-api-key: <insert-api-key>\' \\\n--header \'Content-Type: application/json\' \\\n--data \'{ \n    "amount": <long> \n}\'\n'}], 'x-roblox-rate-limits': {'description': 'See [Throttling](/cloud/guides/data-stores/throttling.md).', 'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 500}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/cloud/v2/universes/{universe_id}/ordered-data-stores/{ordered_data_store_id}/scopes/{scope_id}/entries/{entry_id}:increment', 'httpMethod': 'POST', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/storage#Cloud_IncrementOrderedDataStoreEntry'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Data and memory stores'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.entry import Entry
from ...models.increment_entry_request import IncrementEntryRequest


def _get_kwargs(
    universe_id: str,
    ordered_data_store: str,
    scope: str,
    entry: str,
    *,
    body: IncrementEntryRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ordered-data-stores/v1/universes/{universe_id}/orderedDataStores/{ordered_data_store}/scopes/{scope}/entries/{entry}:increment".format(
            universe_id=quote(str(universe_id), safe=""),
            ordered_data_store=quote(str(ordered_data_store), safe=""),
            scope=quote(str(scope), safe=""),
            entry=quote(str(entry), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | Entry | None:
    if response.status_code == 200:
        response_200 = Entry.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any | Entry]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/storage#OrderedDataStores_IncrementEntry"
)
def sync_detailed(
    universe_id: str,
    ordered_data_store: str,
    scope: str,
    entry: str,
    *,
    client: AuthenticatedClient,
    body: IncrementEntryRequest,
) -> Response[Any | Entry]:
    """Increment Ordered Data Store Entry

     Increments the value of the key by the provided amount and returns the updated entry.

    Known issue: Entry values can increment past the valid range and this may persist in the backend.
    Returned values will clamp to the valid range.

    Args:
        universe_id (str):
        ordered_data_store (str):
        scope (str):
        entry (str):
        body (IncrementEntryRequest): Increments entry value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Entry]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        ordered_data_store=ordered_data_store,
        scope=scope,
        entry=entry,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/storage#OrderedDataStores_IncrementEntry"
)
def sync(
    universe_id: str,
    ordered_data_store: str,
    scope: str,
    entry: str,
    *,
    client: AuthenticatedClient,
    body: IncrementEntryRequest,
) -> Any | Entry | None:
    """Increment Ordered Data Store Entry

     Increments the value of the key by the provided amount and returns the updated entry.

    Known issue: Entry values can increment past the valid range and this may persist in the backend.
    Returned values will clamp to the valid range.

    Args:
        universe_id (str):
        ordered_data_store (str):
        scope (str):
        entry (str):
        body (IncrementEntryRequest): Increments entry value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Entry
    """

    return sync_detailed(
        universe_id=universe_id,
        ordered_data_store=ordered_data_store,
        scope=scope,
        entry=entry,
        client=client,
        body=body,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/storage#OrderedDataStores_IncrementEntry"
)
async def asyncio_detailed(
    universe_id: str,
    ordered_data_store: str,
    scope: str,
    entry: str,
    *,
    client: AuthenticatedClient,
    body: IncrementEntryRequest,
) -> Response[Any | Entry]:
    """Increment Ordered Data Store Entry

     Increments the value of the key by the provided amount and returns the updated entry.

    Known issue: Entry values can increment past the valid range and this may persist in the backend.
    Returned values will clamp to the valid range.

    Args:
        universe_id (str):
        ordered_data_store (str):
        scope (str):
        entry (str):
        body (IncrementEntryRequest): Increments entry value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Entry]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        ordered_data_store=ordered_data_store,
        scope=scope,
        entry=entry,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/storage#OrderedDataStores_IncrementEntry"
)
async def asyncio(
    universe_id: str,
    ordered_data_store: str,
    scope: str,
    entry: str,
    *,
    client: AuthenticatedClient,
    body: IncrementEntryRequest,
) -> Any | Entry | None:
    """Increment Ordered Data Store Entry

     Increments the value of the key by the provided amount and returns the updated entry.

    Known issue: Entry values can increment past the valid range and this may persist in the backend.
    Returned values will clamp to the valid range.

    Args:
        universe_id (str):
        ordered_data_store (str):
        scope (str):
        entry (str):
        body (IncrementEntryRequest): Increments entry value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Entry
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            ordered_data_store=ordered_data_store,
            scope=scope,
            entry=entry,
            client=client,
            body=body,
        )
    ).parsed
