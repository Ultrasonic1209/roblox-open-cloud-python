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
from ...types import Response

"""
{'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/cloud/v2/users/{userId}/inventory-items', 'httpMethod': 'GET', 'description': 'Use filter=badgeIds with the badge ID and read addTime. An unawarded or hidden badge returns an empty list instead of 204.', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/inventories#Cloud_ListInventoryItems'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Badges'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_badges_api_badge_award_response import RobloxBadgesApiBadgeAwardResponse


def _get_kwargs(
    user_id: str,
    badge_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://badges.roblox.com/v3/users/{user_id}/badges/{badge_id}/awarded-date".format(
            user_id=quote(str(user_id), safe=""),
            badge_id=quote(str(badge_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxBadgesApiBadgeAwardResponse | None:
    if response.status_code == 200:
        response_200 = RobloxBadgesApiBadgeAwardResponse.from_dict(response.json())

        return response_200

    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxBadgesApiBadgeAwardResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges__badgeId__awarded_date"
)
def sync_detailed(
    user_id: str,
    badge_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxBadgesApiBadgeAwardResponse]:
    """Gets timestamp for when a single badge was awarded to a user.

     Returns 204 when the user has not been awarded the badge or the badge is filtered from view.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        badge_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxBadgesApiBadgeAwardResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        badge_id=badge_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges__badgeId__awarded_date"
)
def sync(
    user_id: str,
    badge_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxBadgesApiBadgeAwardResponse | None:
    """Gets timestamp for when a single badge was awarded to a user.

     Returns 204 when the user has not been awarded the badge or the badge is filtered from view.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        badge_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxBadgesApiBadgeAwardResponse
    """

    return sync_detailed(
        user_id=user_id,
        badge_id=badge_id,
        client=client,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges__badgeId__awarded_date"
)
async def asyncio_detailed(
    user_id: str,
    badge_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxBadgesApiBadgeAwardResponse]:
    """Gets timestamp for when a single badge was awarded to a user.

     Returns 204 when the user has not been awarded the badge or the badge is filtered from view.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        badge_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxBadgesApiBadgeAwardResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        badge_id=badge_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges__badgeId__awarded_date"
)
async def asyncio(
    user_id: str,
    badge_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxBadgesApiBadgeAwardResponse | None:
    """Gets timestamp for when a single badge was awarded to a user.

     Returns 204 when the user has not been awarded the badge or the badge is filtered from view.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        badge_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxBadgesApiBadgeAwardResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            badge_id=badge_id,
            client=client,
        )
    ).parsed
