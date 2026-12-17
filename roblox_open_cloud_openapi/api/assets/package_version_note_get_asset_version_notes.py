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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'asset.package:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.get_package_version_note_response import GetPackageVersionNoteResponse
from ...types import Unset


def _get_kwargs(
    asset_id: int,
    *,
    version_numbers: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["versionNumbers"] = version_numbers

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/packages-api/v1/packages/assets/{asset_id}/versions/notes".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetPackageVersionNoteResponse | None:
    if response.status_code == 200:
        response_200 = GetPackageVersionNoteResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetPackageVersionNoteResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    asset_id: int,
    *,
    client: AuthenticatedClient,
    version_numbers: str | Unset = UNSET,
) -> Response[GetPackageVersionNoteResponse]:
    """Gets the package version notes for an asset. Can retrieve notes for all versions or specific
    versions.

    Args:
        asset_id (int):
        version_numbers (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetPackageVersionNoteResponse]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        version_numbers=version_numbers,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: int,
    *,
    client: AuthenticatedClient,
    version_numbers: str | Unset = UNSET,
) -> GetPackageVersionNoteResponse | None:
    """Gets the package version notes for an asset. Can retrieve notes for all versions or specific
    versions.

    Args:
        asset_id (int):
        version_numbers (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetPackageVersionNoteResponse
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        version_numbers=version_numbers,
    ).parsed


async def asyncio_detailed(
    asset_id: int,
    *,
    client: AuthenticatedClient,
    version_numbers: str | Unset = UNSET,
) -> Response[GetPackageVersionNoteResponse]:
    """Gets the package version notes for an asset. Can retrieve notes for all versions or specific
    versions.

    Args:
        asset_id (int):
        version_numbers (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetPackageVersionNoteResponse]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        version_numbers=version_numbers,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: int,
    *,
    client: AuthenticatedClient,
    version_numbers: str | Unset = UNSET,
) -> GetPackageVersionNoteResponse | None:
    """Gets the package version notes for an asset. Can retrieve notes for all versions or specific
    versions.

    Args:
        asset_id (int):
        version_numbers (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetPackageVersionNoteResponse
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            version_numbers=version_numbers,
        )
    ).parsed
