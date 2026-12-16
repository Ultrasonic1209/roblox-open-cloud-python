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
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 160}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 160}}, 'x-roblox-scopes': [{'name': 'marketplace.item:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.roblox_catalog_api_catalog_search_detailed_complete_response_item_v2 import (
    RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2,
)


def _get_kwargs(
    item_id: int,
    *,
    item_type: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["itemType"] = item_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://catalog.roblox.com/v1/catalog/items/{item_id}/details".format(
            item_id=quote(str(item_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2 | None:
    if response.status_code == 200:
        response_200 = RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    item_id: int,
    *,
    client: AuthenticatedClient,
    item_type: str,
) -> Response[Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2]:
    """Returns catalog item details, complete with user ownership and economy information.

    Args:
        item_id (int):
        item_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2]
    """

    kwargs = _get_kwargs(
        item_id=item_id,
        item_type=item_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    item_id: int,
    *,
    client: AuthenticatedClient,
    item_type: str,
) -> Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2 | None:
    """Returns catalog item details, complete with user ownership and economy information.

    Args:
        item_id (int):
        item_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2
    """

    return sync_detailed(
        item_id=item_id,
        client=client,
        item_type=item_type,
    ).parsed


async def asyncio_detailed(
    item_id: int,
    *,
    client: AuthenticatedClient,
    item_type: str,
) -> Response[Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2]:
    """Returns catalog item details, complete with user ownership and economy information.

    Args:
        item_id (int):
        item_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2]
    """

    kwargs = _get_kwargs(
        item_id=item_id,
        item_type=item_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    item_id: int,
    *,
    client: AuthenticatedClient,
    item_type: str,
) -> Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2 | None:
    """Returns catalog item details, complete with user ownership and economy information.

    Args:
        item_id (int):
        item_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxCatalogApiCatalogSearchDetailedCompleteResponseItemV2
    """

    return (
        await asyncio_detailed(
            item_id=item_id,
            client=client,
            item_type=item_type,
        )
    ).parsed
