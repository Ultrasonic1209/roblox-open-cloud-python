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
from ...types import Response

"""
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Metadata', 'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/legacy-localization-tables/v1/autolocalization/metadata', 'httpMethod': 'GET', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/localization#get_legacy_localization_tables_v1_autolocalization_metadata'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_game_internationalization_api_auto_localization_metadata_response import (
    RobloxGameInternationalizationApiAutoLocalizationMetadataResponse,
)


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://gameinternationalization.roblox.com/v1/autolocalization/metadata",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGameInternationalizationApiAutoLocalizationMetadataResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/metadata#gameinternationalization_get_v1_autolocalization_metadata"
)
def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse]:
    """Metadata for AutoLocalization Configuration

     Use the Autolocalization controller in LocalizationTables API

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/metadata#gameinternationalization_get_v1_autolocalization_metadata"
)
def sync(
    *,
    client: AuthenticatedClient,
) -> Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse | None:
    """Metadata for AutoLocalization Configuration

     Use the Autolocalization controller in LocalizationTables API

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse
    """

    return sync_detailed(
        client=client,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/metadata#gameinternationalization_get_v1_autolocalization_metadata"
)
async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse]:
    """Metadata for AutoLocalization Configuration

     Use the Autolocalization controller in LocalizationTables API

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/metadata#gameinternationalization_get_v1_autolocalization_metadata"
)
async def asyncio(
    *,
    client: AuthenticatedClient,
) -> Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse | None:
    """Metadata for AutoLocalization Configuration

     Use the Autolocalization controller in LocalizationTables API

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiAutoLocalizationMetadataResponse
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
