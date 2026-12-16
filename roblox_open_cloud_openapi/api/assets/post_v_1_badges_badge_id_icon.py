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
{'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/legacy-game-internationalization/v1/badges/{badgeId}/icons/language-codes/{languageCode}', 'httpMethod': 'POST', 'description': 'A languageCode is required.', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/badges#post_legacy_game_internationalization_v1_badges__badgeId__icons_language_codes__languageCode_'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.post_v1_badges_badge_id_icon_body import PostV1BadgesBadgeIdIconBody
from ...models.roblox_badges_api_icon_upload_response import RobloxBadgesApiIconUploadResponse
from ...types import Unset


def _get_kwargs(
    badge_id: int,
    *,
    body: PostV1BadgesBadgeIdIconBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://badges.roblox.com/v1/badges/{badge_id}/icon".format(
            badge_id=quote(str(badge_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["files"] = body.to_multipart()

    headers["Content-Type"] = "multipart/form-data; boundary=+++"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxBadgesApiIconUploadResponse | None:
    if response.status_code == 200:
        response_200 = RobloxBadgesApiIconUploadResponse.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxBadgesApiIconUploadResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/assets#badges_post_v1_badges__badgeId__icon"
)
def sync_detailed(
    badge_id: int,
    *,
    client: AuthenticatedClient,
    body: PostV1BadgesBadgeIdIconBody | Unset = UNSET,
) -> Response[Any | RobloxBadgesApiIconUploadResponse]:
    """Overwrites a badge icon with a new one.

     Accepts a moderated image upload and updates the badge's icon asset.

    Args:
        badge_id (int):
        body (PostV1BadgesBadgeIdIconBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxBadgesApiIconUploadResponse]
    """

    kwargs = _get_kwargs(
        badge_id=badge_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/assets#badges_post_v1_badges__badgeId__icon"
)
def sync(
    badge_id: int,
    *,
    client: AuthenticatedClient,
    body: PostV1BadgesBadgeIdIconBody | Unset = UNSET,
) -> Any | RobloxBadgesApiIconUploadResponse | None:
    """Overwrites a badge icon with a new one.

     Accepts a moderated image upload and updates the badge's icon asset.

    Args:
        badge_id (int):
        body (PostV1BadgesBadgeIdIconBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxBadgesApiIconUploadResponse
    """

    return sync_detailed(
        badge_id=badge_id,
        client=client,
        body=body,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/assets#badges_post_v1_badges__badgeId__icon"
)
async def asyncio_detailed(
    badge_id: int,
    *,
    client: AuthenticatedClient,
    body: PostV1BadgesBadgeIdIconBody | Unset = UNSET,
) -> Response[Any | RobloxBadgesApiIconUploadResponse]:
    """Overwrites a badge icon with a new one.

     Accepts a moderated image upload and updates the badge's icon asset.

    Args:
        badge_id (int):
        body (PostV1BadgesBadgeIdIconBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxBadgesApiIconUploadResponse]
    """

    kwargs = _get_kwargs(
        badge_id=badge_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/assets#badges_post_v1_badges__badgeId__icon"
)
async def asyncio(
    badge_id: int,
    *,
    client: AuthenticatedClient,
    body: PostV1BadgesBadgeIdIconBody | Unset = UNSET,
) -> Any | RobloxBadgesApiIconUploadResponse | None:
    """Overwrites a badge icon with a new one.

     Accepts a moderated image upload and updates the badge's icon asset.

    Args:
        badge_id (int):
        body (PostV1BadgesBadgeIdIconBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxBadgesApiIconUploadResponse
    """

    return (
        await asyncio_detailed(
            badge_id=badge_id,
            client=client,
            body=body,
        )
    ).parsed
