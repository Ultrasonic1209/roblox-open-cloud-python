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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'marketplace.item:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.roblox_catalog_api_recommendations_array_response import RobloxCatalogApiRecommendationsArrayResponse
from ...types import Unset


def _get_kwargs(
    subject: str,
    *,
    asset_type_id: int | Unset = UNSET,
    bundle_type_id: int | Unset = UNSET,
    num_items: int | Unset = 25,
    asset_id: int | Unset = UNSET,
    bundle_id: int | Unset = 0,
    details: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["assetTypeId"] = asset_type_id

    params["bundleTypeId"] = bundle_type_id

    params["numItems"] = num_items

    params["assetId"] = asset_id

    params["bundleId"] = bundle_id

    params["details"] = details

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://catalog.roblox.com/v2/recommendations/{subject}".format(
            subject=quote(str(subject), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxCatalogApiRecommendationsArrayResponse | None:
    if response.status_code == 200:
        response_200 = RobloxCatalogApiRecommendationsArrayResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxCatalogApiRecommendationsArrayResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    subject: str,
    *,
    client: AuthenticatedClient,
    asset_type_id: int | Unset = UNSET,
    bundle_type_id: int | Unset = UNSET,
    num_items: int | Unset = 25,
    asset_id: int | Unset = UNSET,
    bundle_id: int | Unset = 0,
    details: bool | Unset = False,
) -> Response[Any | RobloxCatalogApiRecommendationsArrayResponse]:
    """Generic recommendations endpoint for various catalog subjects - assets, bundles, user-inventory etc.

    Args:
        subject (str):
        asset_type_id (int | Unset):
        bundle_type_id (int | Unset):
        num_items (int | Unset):  Default: 25.
        asset_id (int | Unset):
        bundle_id (int | Unset):  Default: 0.
        details (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxCatalogApiRecommendationsArrayResponse]
    """

    kwargs = _get_kwargs(
        subject=subject,
        asset_type_id=asset_type_id,
        bundle_type_id=bundle_type_id,
        num_items=num_items,
        asset_id=asset_id,
        bundle_id=bundle_id,
        details=details,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    subject: str,
    *,
    client: AuthenticatedClient,
    asset_type_id: int | Unset = UNSET,
    bundle_type_id: int | Unset = UNSET,
    num_items: int | Unset = 25,
    asset_id: int | Unset = UNSET,
    bundle_id: int | Unset = 0,
    details: bool | Unset = False,
) -> Any | RobloxCatalogApiRecommendationsArrayResponse | None:
    """Generic recommendations endpoint for various catalog subjects - assets, bundles, user-inventory etc.

    Args:
        subject (str):
        asset_type_id (int | Unset):
        bundle_type_id (int | Unset):
        num_items (int | Unset):  Default: 25.
        asset_id (int | Unset):
        bundle_id (int | Unset):  Default: 0.
        details (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxCatalogApiRecommendationsArrayResponse
    """

    return sync_detailed(
        subject=subject,
        client=client,
        asset_type_id=asset_type_id,
        bundle_type_id=bundle_type_id,
        num_items=num_items,
        asset_id=asset_id,
        bundle_id=bundle_id,
        details=details,
    ).parsed


async def asyncio_detailed(
    subject: str,
    *,
    client: AuthenticatedClient,
    asset_type_id: int | Unset = UNSET,
    bundle_type_id: int | Unset = UNSET,
    num_items: int | Unset = 25,
    asset_id: int | Unset = UNSET,
    bundle_id: int | Unset = 0,
    details: bool | Unset = False,
) -> Response[Any | RobloxCatalogApiRecommendationsArrayResponse]:
    """Generic recommendations endpoint for various catalog subjects - assets, bundles, user-inventory etc.

    Args:
        subject (str):
        asset_type_id (int | Unset):
        bundle_type_id (int | Unset):
        num_items (int | Unset):  Default: 25.
        asset_id (int | Unset):
        bundle_id (int | Unset):  Default: 0.
        details (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxCatalogApiRecommendationsArrayResponse]
    """

    kwargs = _get_kwargs(
        subject=subject,
        asset_type_id=asset_type_id,
        bundle_type_id=bundle_type_id,
        num_items=num_items,
        asset_id=asset_id,
        bundle_id=bundle_id,
        details=details,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    subject: str,
    *,
    client: AuthenticatedClient,
    asset_type_id: int | Unset = UNSET,
    bundle_type_id: int | Unset = UNSET,
    num_items: int | Unset = 25,
    asset_id: int | Unset = UNSET,
    bundle_id: int | Unset = 0,
    details: bool | Unset = False,
) -> Any | RobloxCatalogApiRecommendationsArrayResponse | None:
    """Generic recommendations endpoint for various catalog subjects - assets, bundles, user-inventory etc.

    Args:
        subject (str):
        asset_type_id (int | Unset):
        bundle_type_id (int | Unset):
        num_items (int | Unset):  Default: 25.
        asset_id (int | Unset):
        bundle_id (int | Unset):  Default: 0.
        details (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxCatalogApiRecommendationsArrayResponse
    """

    return (
        await asyncio_detailed(
            subject=subject,
            client=client,
            asset_type_id=asset_type_id,
            bundle_type_id=bundle_type_id,
            num_items=num_items,
            asset_id=asset_id,
            bundle_id=bundle_id,
            details=details,
        )
    ).parsed
