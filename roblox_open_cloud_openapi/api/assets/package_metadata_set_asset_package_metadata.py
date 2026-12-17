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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'asset.package:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.set_asset_version_metadata_request import SetAssetVersionMetadataRequest
from ...types import Unset


def _get_kwargs(
    asset_id: int,
    asset_version_number: int,
    *,
    body: SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/packages-api/v1/packages/assets/{asset_id}/versions/{asset_version_number}".format(
            asset_id=quote(str(asset_id), safe=""),
            asset_version_number=quote(str(asset_version_number), safe=""),
        ),
    }

    if isinstance(body, SetAssetVersionMetadataRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, SetAssetVersionMetadataRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, SetAssetVersionMetadataRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, SetAssetVersionMetadataRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    asset_id: int,
    asset_version_number: int,
    *,
    client: AuthenticatedClient,
    body: SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | Unset = UNSET,
) -> Response[Any]:
    """Sets the package metadata for an asset version. This turns an assetversion into a package version.

    Args:
        asset_id (int):
        asset_version_number (int):
        body (SetAssetVersionMetadataRequest | Unset): The request model for the
            SetAssetVersionMetadata endpoint.
        body (SetAssetVersionMetadataRequest | Unset): The request model for the
            SetAssetVersionMetadata endpoint.
        body (SetAssetVersionMetadataRequest | Unset): The request model for the
            SetAssetVersionMetadata endpoint.
        body (SetAssetVersionMetadataRequest | Unset): The request model for the
            SetAssetVersionMetadata endpoint.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        asset_version_number=asset_version_number,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    asset_id: int,
    asset_version_number: int,
    *,
    client: AuthenticatedClient,
    body: SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | SetAssetVersionMetadataRequest
    | Unset = UNSET,
) -> Response[Any]:
    """Sets the package metadata for an asset version. This turns an assetversion into a package version.

    Args:
        asset_id (int):
        asset_version_number (int):
        body (SetAssetVersionMetadataRequest | Unset): The request model for the
            SetAssetVersionMetadata endpoint.
        body (SetAssetVersionMetadataRequest | Unset): The request model for the
            SetAssetVersionMetadata endpoint.
        body (SetAssetVersionMetadataRequest | Unset): The request model for the
            SetAssetVersionMetadata endpoint.
        body (SetAssetVersionMetadataRequest | Unset): The request model for the
            SetAssetVersionMetadata endpoint.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        asset_version_number=asset_version_number,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
