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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets', 'x-roblox-recommended-alternatives': [{'url': 'https://assetdelivery.roblox.com/v2/assets/batch', 'httpMethod': 'POST', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/assets#assetdelivery_post_v2_assets_batch'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_web_assets_batch_asset_request_item import RobloxWebAssetsBatchAssetRequestItem


def _get_kwargs(
    *,
    body: list[RobloxWebAssetsBatchAssetRequestItem] | list[RobloxWebAssetsBatchAssetRequestItem] | Unset = UNSET,
    roblox_place_id: int,
    roblox_browser_asset_request: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Roblox-Place-Id"] = str(roblox_place_id)

    headers["Roblox-Browser-Asset-Request"] = roblox_browser_asset_request

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://assetdelivery.roblox.com/v1/assets/batch",
    }

    if isinstance(body, list[RobloxWebAssetsBatchAssetRequestItem]):
        _kwargs["json"] = []
        for body_item_data in body:
            body_item = body_item_data.to_dict()
            _kwargs["json"].append(body_item)

        headers["Content-Type"] = "application/json"
    if isinstance(body, list[RobloxWebAssetsBatchAssetRequestItem]):
        _kwargs["json"] = []
        for body_item_data in body:
            body_item = body_item_data.to_dict()
            _kwargs["json"].append(body_item)

        headers["Content-Type"] = "text/json"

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


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/assets#assetdelivery_post_v1_assets_batch"
)
def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: list[RobloxWebAssetsBatchAssetRequestItem] | list[RobloxWebAssetsBatchAssetRequestItem] | Unset = UNSET,
    roblox_place_id: int,
    roblox_browser_asset_request: str,
) -> Response[Any]:
    """Retrieves a single download location for each asset in a batch.

    Args:
        roblox_place_id (int):
        roblox_browser_asset_request (str):
        body (list[RobloxWebAssetsBatchAssetRequestItem]):
        body (list[RobloxWebAssetsBatchAssetRequestItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
        roblox_place_id=roblox_place_id,
        roblox_browser_asset_request=roblox_browser_asset_request,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/assets#assetdelivery_post_v1_assets_batch"
)
async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: list[RobloxWebAssetsBatchAssetRequestItem] | list[RobloxWebAssetsBatchAssetRequestItem] | Unset = UNSET,
    roblox_place_id: int,
    roblox_browser_asset_request: str,
) -> Response[Any]:
    """Retrieves a single download location for each asset in a batch.

    Args:
        roblox_place_id (int):
        roblox_browser_asset_request (str):
        body (list[RobloxWebAssetsBatchAssetRequestItem]):
        body (list[RobloxWebAssetsBatchAssetRequestItem]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
        roblox_place_id=roblox_place_id,
        roblox_browser_asset_request=roblox_browser_asset_request,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
