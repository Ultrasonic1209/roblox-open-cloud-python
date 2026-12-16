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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Localization', 'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/legacy-game-internationalization/v1/name-description/games/translation-history', 'httpMethod': 'POST', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/localization#post_legacy_game_internationalization_v1_name_description_games_translation_history'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_game_internationalization_api_get_name_description_history_response import (
    RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse,
)
from ...models.roblox_game_internationalization_api_get_name_description_history_v2_request import (
    RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request,
)


def _get_kwargs(
    *,
    body: RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://gameinternationalization.roblox.com/v1/name-description/games/translation-history",
    }

    if isinstance(body, RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse.from_dict(response.json())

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
) -> Response[Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/localization#gameinternationalization_post_v1_name_description_games_translation_history"
)
def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse]:
    """Gets the history for name or description in a provided language.

    Args:
        body (RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request): A model
            containing request for getting the translation history of
            a content source type's name or description.
        body (RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request): A model
            containing request for getting the translation history of
            a content source type's name or description.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/localization#gameinternationalization_post_v1_name_description_games_translation_history"
)
def sync(
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse | None:
    """Gets the history for name or description in a provided language.

    Args:
        body (RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request): A model
            containing request for getting the translation history of
            a content source type's name or description.
        body (RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request): A model
            containing request for getting the translation history of
            a content source type's name or description.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/localization#gameinternationalization_post_v1_name_description_games_translation_history"
)
async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse]:
    """Gets the history for name or description in a provided language.

    Args:
        body (RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request): A model
            containing request for getting the translation history of
            a content source type's name or description.
        body (RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request): A model
            containing request for getting the translation history of
            a content source type's name or description.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/localization#gameinternationalization_post_v1_name_description_games_translation_history"
)
async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request
    | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse | None:
    """Gets the history for name or description in a provided language.

    Args:
        body (RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request): A model
            containing request for getting the translation history of
            a content source type's name or description.
        body (RobloxGameInternationalizationApiGetNameDescriptionHistoryV2Request): A model
            containing request for getting the translation history of
            a content source type's name or description.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiGetNameDescriptionHistoryResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
