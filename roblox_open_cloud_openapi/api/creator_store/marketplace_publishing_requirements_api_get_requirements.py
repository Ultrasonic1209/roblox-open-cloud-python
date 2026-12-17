from http import HTTPStatus
from typing import TYPE_CHECKING, Any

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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 300}, 'perIpOauth2Override': {'period': 'MINUTE', 'maxInPeriod': 300}}, 'x-roblox-scopes': [{'name': 'creator-store-product:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Creator Store'}
"""


from ...models.asset_sub_type import AssetSubType
from ...models.asset_type import AssetType
from ...models.marketplace_publishing_requirements_api_get_requirements_response import (
    MarketplacePublishingRequirementsApiGetRequirementsResponse,
)
from ...models.marketplace_type import MarketplaceType
from ...models.requirement_check import RequirementCheck
from ...types import Unset


def _get_kwargs(
    *,
    marketplace_type: MarketplaceType | Unset = UNSET,
    asset_type: AssetType | Unset = UNSET,
    asset_sub_types: list[AssetSubType] | Unset = UNSET,
    asset_id: int | Unset = UNSET,
    asset_version_number: int | Unset = UNSET,
    requirement_checks: list[RequirementCheck] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_marketplace_type: str | Unset = UNSET
    if not isinstance(marketplace_type, Unset):
        json_marketplace_type = marketplace_type.value

    params["MarketplaceType"] = json_marketplace_type

    json_asset_type: str | Unset = UNSET
    if not isinstance(asset_type, Unset):
        json_asset_type = asset_type.value

    params["AssetType"] = json_asset_type

    json_asset_sub_types: list[str] | Unset = UNSET
    if not isinstance(asset_sub_types, Unset):
        json_asset_sub_types = []
        for asset_sub_types_item_data in asset_sub_types:
            asset_sub_types_item = asset_sub_types_item_data.value
            json_asset_sub_types.append(asset_sub_types_item)

    params["AssetSubTypes"] = json_asset_sub_types

    params["AssetId"] = asset_id

    params["AssetVersionNumber"] = asset_version_number

    json_requirement_checks: list[str] | Unset = UNSET
    if not isinstance(requirement_checks, Unset):
        json_requirement_checks = []
        for requirement_checks_item_data in requirement_checks:
            requirement_checks_item = requirement_checks_item_data.value
            json_requirement_checks.append(requirement_checks_item)

    params["RequirementChecks"] = json_requirement_checks

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/marketplace-publishing-requirements-api/v1/requirements",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> MarketplacePublishingRequirementsApiGetRequirementsResponse | None:
    if response.status_code == 200:
        response_200 = MarketplacePublishingRequirementsApiGetRequirementsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[MarketplacePublishingRequirementsApiGetRequirementsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    marketplace_type: MarketplaceType | Unset = UNSET,
    asset_type: AssetType | Unset = UNSET,
    asset_sub_types: list[AssetSubType] | Unset = UNSET,
    asset_id: int | Unset = UNSET,
    asset_version_number: int | Unset = UNSET,
    requirement_checks: list[RequirementCheck] | Unset = UNSET,
) -> Response[MarketplacePublishingRequirementsApiGetRequirementsResponse]:
    """Gets publishing and pricing requirements for a given CreatorStore product and Creator

    Args:
        marketplace_type (MarketplaceType | Unset):
        asset_type (AssetType | Unset):
        asset_sub_types (list[AssetSubType] | Unset):
        asset_id (int | Unset):
        asset_version_number (int | Unset):
        requirement_checks (list[RequirementCheck] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketplacePublishingRequirementsApiGetRequirementsResponse]
    """

    kwargs = _get_kwargs(
        marketplace_type=marketplace_type,
        asset_type=asset_type,
        asset_sub_types=asset_sub_types,
        asset_id=asset_id,
        asset_version_number=asset_version_number,
        requirement_checks=requirement_checks,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    marketplace_type: MarketplaceType | Unset = UNSET,
    asset_type: AssetType | Unset = UNSET,
    asset_sub_types: list[AssetSubType] | Unset = UNSET,
    asset_id: int | Unset = UNSET,
    asset_version_number: int | Unset = UNSET,
    requirement_checks: list[RequirementCheck] | Unset = UNSET,
) -> MarketplacePublishingRequirementsApiGetRequirementsResponse | None:
    """Gets publishing and pricing requirements for a given CreatorStore product and Creator

    Args:
        marketplace_type (MarketplaceType | Unset):
        asset_type (AssetType | Unset):
        asset_sub_types (list[AssetSubType] | Unset):
        asset_id (int | Unset):
        asset_version_number (int | Unset):
        requirement_checks (list[RequirementCheck] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketplacePublishingRequirementsApiGetRequirementsResponse
    """

    return sync_detailed(
        client=client,
        marketplace_type=marketplace_type,
        asset_type=asset_type,
        asset_sub_types=asset_sub_types,
        asset_id=asset_id,
        asset_version_number=asset_version_number,
        requirement_checks=requirement_checks,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    marketplace_type: MarketplaceType | Unset = UNSET,
    asset_type: AssetType | Unset = UNSET,
    asset_sub_types: list[AssetSubType] | Unset = UNSET,
    asset_id: int | Unset = UNSET,
    asset_version_number: int | Unset = UNSET,
    requirement_checks: list[RequirementCheck] | Unset = UNSET,
) -> Response[MarketplacePublishingRequirementsApiGetRequirementsResponse]:
    """Gets publishing and pricing requirements for a given CreatorStore product and Creator

    Args:
        marketplace_type (MarketplaceType | Unset):
        asset_type (AssetType | Unset):
        asset_sub_types (list[AssetSubType] | Unset):
        asset_id (int | Unset):
        asset_version_number (int | Unset):
        requirement_checks (list[RequirementCheck] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MarketplacePublishingRequirementsApiGetRequirementsResponse]
    """

    kwargs = _get_kwargs(
        marketplace_type=marketplace_type,
        asset_type=asset_type,
        asset_sub_types=asset_sub_types,
        asset_id=asset_id,
        asset_version_number=asset_version_number,
        requirement_checks=requirement_checks,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    marketplace_type: MarketplaceType | Unset = UNSET,
    asset_type: AssetType | Unset = UNSET,
    asset_sub_types: list[AssetSubType] | Unset = UNSET,
    asset_id: int | Unset = UNSET,
    asset_version_number: int | Unset = UNSET,
    requirement_checks: list[RequirementCheck] | Unset = UNSET,
) -> MarketplacePublishingRequirementsApiGetRequirementsResponse | None:
    """Gets publishing and pricing requirements for a given CreatorStore product and Creator

    Args:
        marketplace_type (MarketplaceType | Unset):
        asset_type (AssetType | Unset):
        asset_sub_types (list[AssetSubType] | Unset):
        asset_id (int | Unset):
        asset_version_number (int | Unset):
        requirement_checks (list[RequirementCheck] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MarketplacePublishingRequirementsApiGetRequirementsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            marketplace_type=marketplace_type,
            asset_type=asset_type,
            asset_sub_types=asset_sub_types,
            asset_id=asset_id,
            asset_version_number=asset_version_number,
            requirement_checks=requirement_checks,
        )
    ).parsed
