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


from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 6000}}, 'x-roblox-scopes': [{'name': 'asset.audio:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.get_audio_metadata_response import GetAudioMetadataResponse
from ...models.status import Status
from ...types import Unset


def _get_kwargs(
    *,
    asset_ids: list[int] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_asset_ids: list[int] | Unset = UNSET
    if not isinstance(asset_ids, Unset):
        json_asset_ids = asset_ids

    params["assetIds"] = json_asset_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/asset-metadata-retrieval-service/v1/audio/metadata",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetAudioMetadataResponse | Status:
    if response.status_code == 200:
        response_200 = GetAudioMetadataResponse.from_dict(response.json())

        return response_200

    response_default = Status.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetAudioMetadataResponse | Status]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    asset_ids: list[int] | Unset = UNSET,
) -> Response[GetAudioMetadataResponse | Status]:
    """Gets audio metadata for the given asset ids.

    Args:
        asset_ids (list[int] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAudioMetadataResponse | Status]
    """

    kwargs = _get_kwargs(
        asset_ids=asset_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    asset_ids: list[int] | Unset = UNSET,
) -> GetAudioMetadataResponse | Status | None:
    """Gets audio metadata for the given asset ids.

    Args:
        asset_ids (list[int] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAudioMetadataResponse | Status
    """

    return sync_detailed(
        client=client,
        asset_ids=asset_ids,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    asset_ids: list[int] | Unset = UNSET,
) -> Response[GetAudioMetadataResponse | Status]:
    """Gets audio metadata for the given asset ids.

    Args:
        asset_ids (list[int] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAudioMetadataResponse | Status]
    """

    kwargs = _get_kwargs(
        asset_ids=asset_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    asset_ids: list[int] | Unset = UNSET,
) -> GetAudioMetadataResponse | Status | None:
    """Gets audio metadata for the given asset ids.

    Args:
        asset_ids (list[int] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAudioMetadataResponse | Status
    """

    return (
        await asyncio_detailed(
            client=client,
            asset_ids=asset_ids,
        )
    ).parsed
