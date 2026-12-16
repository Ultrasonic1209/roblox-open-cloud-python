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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Game passes', 'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/legacy-game-internationalization/v1/game-passes/{gamePassId}/name-description/language-codes/{languageCode}', 'httpMethod': 'PATCH', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/game-passes#patch_legacy_game_internationalization_v1_game_passes__gamePassId__name_description_language_codes__languageCode_'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_game_internationalization_api_update_game_pass_name_description_request import (
    RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest,
)
from ...models.roblox_game_internationalization_api_update_game_pass_name_description_response import (
    RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse,
)


def _get_kwargs(
    game_pass_id: int,
    language_code: str,
    *,
    body: RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://gameinternationalization.roblox.com/v1/game-passes/{game_pass_id}/name-description/language-codes/{language_code}".format(
            game_pass_id=quote(str(game_pass_id), safe=""),
            language_code=quote(str(language_code), safe=""),
        ),
    }

    if isinstance(body, RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/game-passes#gameinternationalization_patch_v1_game_passes__gamePassId__name_description_language_codes__languageCode_"
)
def sync_detailed(
    game_pass_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse]:
    """Update localized name and description of a game pass

    Args:
        game_pass_id (int):
        language_code (str):
        body (RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest): A request
            model for updating game pass name and description
        body (RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest): A request
            model for updating game pass name and description

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse]
    """

    kwargs = _get_kwargs(
        game_pass_id=game_pass_id,
        language_code=language_code,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/game-passes#gameinternationalization_patch_v1_game_passes__gamePassId__name_description_language_codes__languageCode_"
)
def sync(
    game_pass_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse | None:
    """Update localized name and description of a game pass

    Args:
        game_pass_id (int):
        language_code (str):
        body (RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest): A request
            model for updating game pass name and description
        body (RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest): A request
            model for updating game pass name and description

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse
    """

    return sync_detailed(
        game_pass_id=game_pass_id,
        language_code=language_code,
        client=client,
        body=body,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/game-passes#gameinternationalization_patch_v1_game_passes__gamePassId__name_description_language_codes__languageCode_"
)
async def asyncio_detailed(
    game_pass_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | Unset = UNSET,
) -> Response[Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse]:
    """Update localized name and description of a game pass

    Args:
        game_pass_id (int):
        language_code (str):
        body (RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest): A request
            model for updating game pass name and description
        body (RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest): A request
            model for updating game pass name and description

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse]
    """

    kwargs = _get_kwargs(
        game_pass_id=game_pass_id,
        language_code=language_code,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/game-passes#gameinternationalization_patch_v1_game_passes__gamePassId__name_description_language_codes__languageCode_"
)
async def asyncio(
    game_pass_id: int,
    language_code: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest
    | Unset = UNSET,
) -> Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse | None:
    """Update localized name and description of a game pass

    Args:
        game_pass_id (int):
        language_code (str):
        body (RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest): A request
            model for updating game pass name and description
        body (RobloxGameInternationalizationApiUpdateGamePassNameDescriptionRequest): A request
            model for updating game pass name and description

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGameInternationalizationApiUpdateGamePassNameDescriptionResponse
    """

    return (
        await asyncio_detailed(
            game_pass_id=game_pass_id,
            language_code=language_code,
            client=client,
            body=body,
        )
    ).parsed
