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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Localization', 'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/legacy-game-internationalization/v1/game-thumbnails/games/{gameId}/language-codes/{languageCode}/image', 'httpMethod': 'POST', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/localization#post_legacy_game_internationalization_v1_game_thumbnails_games__gameId__language_codes__languageCode__image'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.post_v1_game_thumbnails_games_game_id_language_codes_language_code_image_body import (
    PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody,
)
from ...models.roblox_game_internationalization_api_models_response_upload_image_for_game_thumbnail_response import (
    RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse,
)
from ...types import Unset


def _get_kwargs(
    game_id: int,
    language_code: str,
    *,
    body: PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://gameinternationalization.roblox.com/v1/game-thumbnails/games/{game_id}/language-codes/{language_code}/image".format(
            game_id=quote(str(game_id), safe=""),
            language_code=quote(str(language_code), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse.from_dict(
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

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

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
) -> Response[Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/localization#gameinternationalization_post_v1_game_thumbnails_games__gameId__language_codes__languageCode__image"
)
def sync_detailed(
    game_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse]:
    """Uploads a localized game thumbnail.

     Cannot update the experience's source language. To update primary experience detail page thumbnails,
    use PATCH /assets/v1/assets/{placeId}?updateMask=previews.

    Args:
        game_id (int):
        language_code (str):
        body (PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse]
    """

    kwargs = _get_kwargs(
        game_id=game_id,
        language_code=language_code,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/localization#gameinternationalization_post_v1_game_thumbnails_games__gameId__language_codes__languageCode__image"
)
def sync(
    game_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse | None:
    """Uploads a localized game thumbnail.

     Cannot update the experience's source language. To update primary experience detail page thumbnails,
    use PATCH /assets/v1/assets/{placeId}?updateMask=previews.

    Args:
        game_id (int):
        language_code (str):
        body (PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse
    """

    return sync_detailed(
        game_id=game_id,
        language_code=language_code,
        client=client,
        body=body,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/localization#gameinternationalization_post_v1_game_thumbnails_games__gameId__language_codes__languageCode__image"
)
async def asyncio_detailed(
    game_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse]:
    """Uploads a localized game thumbnail.

     Cannot update the experience's source language. To update primary experience detail page thumbnails,
    use PATCH /assets/v1/assets/{placeId}?updateMask=previews.

    Args:
        game_id (int):
        language_code (str):
        body (PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse]
    """

    kwargs = _get_kwargs(
        game_id=game_id,
        language_code=language_code,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/localization#gameinternationalization_post_v1_game_thumbnails_games__gameId__language_codes__languageCode__image"
)
async def asyncio(
    game_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse | None:
    """Uploads a localized game thumbnail.

     Cannot update the experience's source language. To update primary experience detail page thumbnails,
    use PATCH /assets/v1/assets/{placeId}?updateMask=previews.

    Args:
        game_id (int):
        language_code (str):
        body (PostV1GameThumbnailsGamesGameIdLanguageCodesLanguageCodeImageBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiModelsResponseUploadImageForGameThumbnailResponse
    """

    return (
        await asyncio_detailed(
            game_id=game_id,
            language_code=language_code,
            client=client,
            body=body,
        )
    ).parsed
