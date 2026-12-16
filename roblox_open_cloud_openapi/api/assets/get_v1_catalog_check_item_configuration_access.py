from http import HTTPStatus
from typing import TYPE_CHECKING, Any, cast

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


from ...models.roblox_catalog_api_check_item_configuration_access_response import (
    RobloxCatalogApiCheckItemConfigurationAccessResponse,
)


def _get_kwargs(
    *,
    item_id: int,
    item_type: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["itemId"] = item_id

    params["itemType"] = item_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://catalog.roblox.com/v1/catalog/check-item-configuration-access",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxCatalogApiCheckItemConfigurationAccessResponse | None:
    if response.status_code == 200:
        response_200 = RobloxCatalogApiCheckItemConfigurationAccessResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxCatalogApiCheckItemConfigurationAccessResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    item_id: int,
    item_type: str,
) -> Response[Any | RobloxCatalogApiCheckItemConfigurationAccessResponse]:
    """Returns whether the user has access to configure the item.

    Args:
        item_id (int):
        item_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxCatalogApiCheckItemConfigurationAccessResponse]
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
    *,
    client: AuthenticatedClient,
    item_id: int,
    item_type: str,
) -> Any | RobloxCatalogApiCheckItemConfigurationAccessResponse | None:
    """Returns whether the user has access to configure the item.

    Args:
        item_id (int):
        item_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxCatalogApiCheckItemConfigurationAccessResponse
    """

    return sync_detailed(
        client=client,
        item_id=item_id,
        item_type=item_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    item_id: int,
    item_type: str,
) -> Response[Any | RobloxCatalogApiCheckItemConfigurationAccessResponse]:
    """Returns whether the user has access to configure the item.

    Args:
        item_id (int):
        item_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxCatalogApiCheckItemConfigurationAccessResponse]
    """

    kwargs = _get_kwargs(
        item_id=item_id,
        item_type=item_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    item_id: int,
    item_type: str,
) -> Any | RobloxCatalogApiCheckItemConfigurationAccessResponse | None:
    """Returns whether the user has access to configure the item.

    Args:
        item_id (int):
        item_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxCatalogApiCheckItemConfigurationAccessResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            item_id=item_id,
            item_type=item_type,
        )
    ).parsed
