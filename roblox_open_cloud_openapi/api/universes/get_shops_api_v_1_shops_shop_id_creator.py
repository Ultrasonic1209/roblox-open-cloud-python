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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 120}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 120}}, 'x-roblox-scopes': [{'name': 'universe.shop:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.get_shop_config_response import GetShopConfigResponse
from ...models.shop_view_type import ShopViewType
from ...types import Unset


def _get_kwargs(
    shop_id: int,
    *,
    shop_view: ShopViewType | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_shop_view: str | Unset = UNSET
    if not isinstance(shop_view, Unset):
        json_shop_view = shop_view.value

    params["shopView"] = json_shop_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/shops-api/v1/shops/{shop_id}/creator".format(
            shop_id=quote(str(shop_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> GetShopConfigResponse | None:
    if response.status_code == 200:
        response_200 = GetShopConfigResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetShopConfigResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    shop_id: int,
    *,
    client: AuthenticatedClient,
    shop_view: ShopViewType | Unset = UNSET,
) -> Response[GetShopConfigResponse]:
    """Returns the creator-facing shop configuration for a given shop.

    Args:
        shop_id (int):
        shop_view (ShopViewType | Unset): Controls how much detail is returned for a shop config
            response.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetShopConfigResponse]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        shop_view=shop_view,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    shop_id: int,
    *,
    client: AuthenticatedClient,
    shop_view: ShopViewType | Unset = UNSET,
) -> GetShopConfigResponse | None:
    """Returns the creator-facing shop configuration for a given shop.

    Args:
        shop_id (int):
        shop_view (ShopViewType | Unset): Controls how much detail is returned for a shop config
            response.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetShopConfigResponse
    """

    return sync_detailed(
        shop_id=shop_id,
        client=client,
        shop_view=shop_view,
    ).parsed


async def asyncio_detailed(
    shop_id: int,
    *,
    client: AuthenticatedClient,
    shop_view: ShopViewType | Unset = UNSET,
) -> Response[GetShopConfigResponse]:
    """Returns the creator-facing shop configuration for a given shop.

    Args:
        shop_id (int):
        shop_view (ShopViewType | Unset): Controls how much detail is returned for a shop config
            response.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetShopConfigResponse]
    """

    kwargs = _get_kwargs(
        shop_id=shop_id,
        shop_view=shop_view,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    shop_id: int,
    *,
    client: AuthenticatedClient,
    shop_view: ShopViewType | Unset = UNSET,
) -> GetShopConfigResponse | None:
    """Returns the creator-facing shop configuration for a given shop.

    Args:
        shop_id (int):
        shop_view (ShopViewType | Unset): Controls how much detail is returned for a shop config
            response.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetShopConfigResponse
    """

    return (
        await asyncio_detailed(
            shop_id=shop_id,
            client=client,
            shop_view=shop_view,
        )
    ).parsed
