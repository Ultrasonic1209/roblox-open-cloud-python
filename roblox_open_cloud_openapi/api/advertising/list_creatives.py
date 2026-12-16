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
{'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 120}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 120}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'ad.campaign:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Advertising'}
"""


from ...models.error_envelope import ErrorEnvelope
from ...models.list_creatives_asset_type import ListCreativesAssetType
from ...models.list_creatives_response import ListCreativesResponse
from ...types import Unset


def _get_kwargs(
    *,
    group_id: str | Unset = UNSET,
    universe_id: str | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    asset_type: ListCreativesAssetType | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["groupId"] = group_id

    params["universeId"] = universe_id

    params["isArchived"] = is_archived

    json_asset_type: str | Unset = UNSET
    if not isinstance(asset_type, Unset):
        json_asset_type = asset_type.value

    params["assetType"] = json_asset_type

    params["maxPageSize"] = max_page_size

    params["pageToken"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ads-management/v1/creatives",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorEnvelope | ListCreativesResponse | None:
    if response.status_code == 200:
        response_200 = ListCreativesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorEnvelope.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = ErrorEnvelope.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = ErrorEnvelope.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ErrorEnvelope.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorEnvelope | ListCreativesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    group_id: str | Unset = UNSET,
    universe_id: str | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    asset_type: ListCreativesAssetType | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ErrorEnvelope | ListCreativesResponse]:
    """List creatives

     Lists the reusable creatives saved to the caller's billing account. Each creative includes its
    assetId, name, moderation status, dimensions, and source. Use each creative's assetId (a decimal
    string) in GET /creatives/{id} and PATCH /creatives/{id}. The separate id field is a library
    registration UUID and cannot be used in those paths; it returns 404. Use isArchived to filter by
    archive state. Results are paginated with a cursor (pageToken). A filtered page can be short or
    empty while more results remain; continue until nextPageToken is absent.

    Args:
        group_id (str | Unset):
        universe_id (str | Unset):
        is_archived (bool | Unset):
        asset_type (ListCreativesAssetType | Unset):
        max_page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | ListCreativesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        universe_id=universe_id,
        is_archived=is_archived,
        asset_type=asset_type,
        max_page_size=max_page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    group_id: str | Unset = UNSET,
    universe_id: str | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    asset_type: ListCreativesAssetType | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ErrorEnvelope | ListCreativesResponse | None:
    """List creatives

     Lists the reusable creatives saved to the caller's billing account. Each creative includes its
    assetId, name, moderation status, dimensions, and source. Use each creative's assetId (a decimal
    string) in GET /creatives/{id} and PATCH /creatives/{id}. The separate id field is a library
    registration UUID and cannot be used in those paths; it returns 404. Use isArchived to filter by
    archive state. Results are paginated with a cursor (pageToken). A filtered page can be short or
    empty while more results remain; continue until nextPageToken is absent.

    Args:
        group_id (str | Unset):
        universe_id (str | Unset):
        is_archived (bool | Unset):
        asset_type (ListCreativesAssetType | Unset):
        max_page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | ListCreativesResponse
    """

    return sync_detailed(
        client=client,
        group_id=group_id,
        universe_id=universe_id,
        is_archived=is_archived,
        asset_type=asset_type,
        max_page_size=max_page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    group_id: str | Unset = UNSET,
    universe_id: str | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    asset_type: ListCreativesAssetType | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ErrorEnvelope | ListCreativesResponse]:
    """List creatives

     Lists the reusable creatives saved to the caller's billing account. Each creative includes its
    assetId, name, moderation status, dimensions, and source. Use each creative's assetId (a decimal
    string) in GET /creatives/{id} and PATCH /creatives/{id}. The separate id field is a library
    registration UUID and cannot be used in those paths; it returns 404. Use isArchived to filter by
    archive state. Results are paginated with a cursor (pageToken). A filtered page can be short or
    empty while more results remain; continue until nextPageToken is absent.

    Args:
        group_id (str | Unset):
        universe_id (str | Unset):
        is_archived (bool | Unset):
        asset_type (ListCreativesAssetType | Unset):
        max_page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorEnvelope | ListCreativesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        universe_id=universe_id,
        is_archived=is_archived,
        asset_type=asset_type,
        max_page_size=max_page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    group_id: str | Unset = UNSET,
    universe_id: str | Unset = UNSET,
    is_archived: bool | Unset = UNSET,
    asset_type: ListCreativesAssetType | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ErrorEnvelope | ListCreativesResponse | None:
    """List creatives

     Lists the reusable creatives saved to the caller's billing account. Each creative includes its
    assetId, name, moderation status, dimensions, and source. Use each creative's assetId (a decimal
    string) in GET /creatives/{id} and PATCH /creatives/{id}. The separate id field is a library
    registration UUID and cannot be used in those paths; it returns 404. Use isArchived to filter by
    archive state. Results are paginated with a cursor (pageToken). A filtered page can be short or
    empty while more results remain; continue until nextPageToken is absent.

    Args:
        group_id (str | Unset):
        universe_id (str | Unset):
        is_archived (bool | Unset):
        asset_type (ListCreativesAssetType | Unset):
        max_page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorEnvelope | ListCreativesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            group_id=group_id,
            universe_id=universe_id,
            is_archived=is_archived,
            asset_type=asset_type,
            max_page_size=max_page_size,
            page_token=page_token,
        )
    ).parsed
