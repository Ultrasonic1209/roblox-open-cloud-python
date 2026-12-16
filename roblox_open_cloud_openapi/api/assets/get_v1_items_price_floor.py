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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 10}, 'perIpApiKeyOverride': {'period': 'SECOND', 'maxInPeriod': 10}}, 'x-roblox-scopes': [{'name': 'marketplace.item:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.get_v1_items_price_floor_asset_type import GetV1ItemsPriceFloorAssetType
from ...models.get_v1_items_price_floor_bundle_type import GetV1ItemsPriceFloorBundleType
from ...models.get_v1_items_price_floor_collectible_item_type import GetV1ItemsPriceFloorCollectibleItemType
from ...models.get_v1_items_price_floor_creation_type import GetV1ItemsPriceFloorCreationType
from ...models.roblox_item_configuration_api_models_response_get_price_floor_response import (
    RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse,
)
from ...types import Unset


def _get_kwargs(
    *,
    collectible_item_type: GetV1ItemsPriceFloorCollectibleItemType,
    creation_type: GetV1ItemsPriceFloorCreationType,
    is_pbr: bool,
    is_emissive: bool,
    asset_type: GetV1ItemsPriceFloorAssetType | Unset = UNSET,
    bundle_type: GetV1ItemsPriceFloorBundleType | Unset = UNSET,
    category_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_collectible_item_type = collectible_item_type.value
    params["collectibleItemType"] = json_collectible_item_type

    json_creation_type = creation_type.value
    params["creationType"] = json_creation_type

    params["isPbr"] = is_pbr

    params["isEmissive"] = is_emissive

    json_asset_type: int | Unset = UNSET
    if not isinstance(asset_type, Unset):
        json_asset_type = asset_type.value

    params["assetType"] = json_asset_type

    json_bundle_type: int | Unset = UNSET
    if not isinstance(bundle_type, Unset):
        json_bundle_type = bundle_type.value

    params["bundleType"] = json_bundle_type

    params["categoryId"] = category_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://itemconfiguration.roblox.com/v1/items/price-floor",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse | None:
    if response.status_code == 200:
        response_200 = RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    collectible_item_type: GetV1ItemsPriceFloorCollectibleItemType,
    creation_type: GetV1ItemsPriceFloorCreationType,
    is_pbr: bool,
    is_emissive: bool,
    asset_type: GetV1ItemsPriceFloorAssetType | Unset = UNSET,
    bundle_type: GetV1ItemsPriceFloorBundleType | Unset = UNSET,
    category_id: str | Unset = UNSET,
) -> Response[Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse]:
    """Get the price floor.

    Args:
        collectible_item_type (GetV1ItemsPriceFloorCollectibleItemType):
        creation_type (GetV1ItemsPriceFloorCreationType):
        is_pbr (bool):
        is_emissive (bool):
        asset_type (GetV1ItemsPriceFloorAssetType | Unset):
        bundle_type (GetV1ItemsPriceFloorBundleType | Unset):
        category_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse]
    """

    kwargs = _get_kwargs(
        collectible_item_type=collectible_item_type,
        creation_type=creation_type,
        is_pbr=is_pbr,
        is_emissive=is_emissive,
        asset_type=asset_type,
        bundle_type=bundle_type,
        category_id=category_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    collectible_item_type: GetV1ItemsPriceFloorCollectibleItemType,
    creation_type: GetV1ItemsPriceFloorCreationType,
    is_pbr: bool,
    is_emissive: bool,
    asset_type: GetV1ItemsPriceFloorAssetType | Unset = UNSET,
    bundle_type: GetV1ItemsPriceFloorBundleType | Unset = UNSET,
    category_id: str | Unset = UNSET,
) -> Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse | None:
    """Get the price floor.

    Args:
        collectible_item_type (GetV1ItemsPriceFloorCollectibleItemType):
        creation_type (GetV1ItemsPriceFloorCreationType):
        is_pbr (bool):
        is_emissive (bool):
        asset_type (GetV1ItemsPriceFloorAssetType | Unset):
        bundle_type (GetV1ItemsPriceFloorBundleType | Unset):
        category_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse
    """

    return sync_detailed(
        client=client,
        collectible_item_type=collectible_item_type,
        creation_type=creation_type,
        is_pbr=is_pbr,
        is_emissive=is_emissive,
        asset_type=asset_type,
        bundle_type=bundle_type,
        category_id=category_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    collectible_item_type: GetV1ItemsPriceFloorCollectibleItemType,
    creation_type: GetV1ItemsPriceFloorCreationType,
    is_pbr: bool,
    is_emissive: bool,
    asset_type: GetV1ItemsPriceFloorAssetType | Unset = UNSET,
    bundle_type: GetV1ItemsPriceFloorBundleType | Unset = UNSET,
    category_id: str | Unset = UNSET,
) -> Response[Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse]:
    """Get the price floor.

    Args:
        collectible_item_type (GetV1ItemsPriceFloorCollectibleItemType):
        creation_type (GetV1ItemsPriceFloorCreationType):
        is_pbr (bool):
        is_emissive (bool):
        asset_type (GetV1ItemsPriceFloorAssetType | Unset):
        bundle_type (GetV1ItemsPriceFloorBundleType | Unset):
        category_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse]
    """

    kwargs = _get_kwargs(
        collectible_item_type=collectible_item_type,
        creation_type=creation_type,
        is_pbr=is_pbr,
        is_emissive=is_emissive,
        asset_type=asset_type,
        bundle_type=bundle_type,
        category_id=category_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    collectible_item_type: GetV1ItemsPriceFloorCollectibleItemType,
    creation_type: GetV1ItemsPriceFloorCreationType,
    is_pbr: bool,
    is_emissive: bool,
    asset_type: GetV1ItemsPriceFloorAssetType | Unset = UNSET,
    bundle_type: GetV1ItemsPriceFloorBundleType | Unset = UNSET,
    category_id: str | Unset = UNSET,
) -> Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse | None:
    """Get the price floor.

    Args:
        collectible_item_type (GetV1ItemsPriceFloorCollectibleItemType):
        creation_type (GetV1ItemsPriceFloorCreationType):
        is_pbr (bool):
        is_emissive (bool):
        asset_type (GetV1ItemsPriceFloorAssetType | Unset):
        bundle_type (GetV1ItemsPriceFloorBundleType | Unset):
        category_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxItemConfigurationApiModelsResponseGetPriceFloorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            collectible_item_type=collectible_item_type,
            creation_type=creation_type,
            is_pbr=is_pbr,
            is_emissive=is_emissive,
            asset_type=asset_type,
            bundle_type=bundle_type,
            category_id=category_id,
        )
    ).parsed
