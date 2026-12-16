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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Developer products', 'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/legacy-game-internationalization/v1/developer-products/{developerProductId}/name-description/language-codes/{languageCode}', 'httpMethod': 'PATCH', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/developer-products#patch_legacy_game_internationalization_v1_developer_products__developerProductId__name_description_language_codes__languageCode_'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_game_internationalization_api_update_developer_product_name_description_request import (
    RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest,
)
from ...models.roblox_game_internationalization_api_update_developer_product_name_description_response import (
    RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse,
)


def _get_kwargs(
    developer_product_id: int,
    language_code: str,
    *,
    body: RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://gameinternationalization.roblox.com/v1/developer-products/{developer_product_id}/name-description/language-codes/{language_code}".format(
            developer_product_id=quote(str(developer_product_id), safe=""),
            language_code=quote(str(language_code), safe=""),
        ),
    }

    if isinstance(body, RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/developer-products#gameinternationalization_patch_v1_developer_products__developerProductId__name_description_language_codes__languageCode_"
)
def sync_detailed(
    developer_product_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse]:
    """Update localized name and description of a developer product

    Args:
        developer_product_id (int):
        language_code (str):
        body (RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest): A
            request model for updating developer product name and description
        body (RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest): A
            request model for updating developer product name and description

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse]
    """

    kwargs = _get_kwargs(
        developer_product_id=developer_product_id,
        language_code=language_code,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/developer-products#gameinternationalization_patch_v1_developer_products__developerProductId__name_description_language_codes__languageCode_"
)
def sync(
    developer_product_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse | None:
    """Update localized name and description of a developer product

    Args:
        developer_product_id (int):
        language_code (str):
        body (RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest): A
            request model for updating developer product name and description
        body (RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest): A
            request model for updating developer product name and description

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse
    """

    return sync_detailed(
        developer_product_id=developer_product_id,
        language_code=language_code,
        client=client,
        body=body,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/developer-products#gameinternationalization_patch_v1_developer_products__developerProductId__name_description_language_codes__languageCode_"
)
async def asyncio_detailed(
    developer_product_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse]:
    """Update localized name and description of a developer product

    Args:
        developer_product_id (int):
        language_code (str):
        body (RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest): A
            request model for updating developer product name and description
        body (RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest): A
            request model for updating developer product name and description

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse]
    """

    kwargs = _get_kwargs(
        developer_product_id=developer_product_id,
        language_code=language_code,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/developer-products#gameinternationalization_patch_v1_developer_products__developerProductId__name_description_language_codes__languageCode_"
)
async def asyncio(
    developer_product_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest
    | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse | None:
    """Update localized name and description of a developer product

    Args:
        developer_product_id (int):
        language_code (str):
        body (RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest): A
            request model for updating developer product name and description
        body (RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionRequest): A
            request model for updating developer product name and description

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiUpdateDeveloperProductNameDescriptionResponse
    """

    return (
        await asyncio_detailed(
            developer_product_id=developer_product_id,
            language_code=language_code,
            client=client,
            body=body,
        )
    ).parsed
