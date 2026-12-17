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
{'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/cloud/v2/users/{userId}/inventory-items', 'httpMethod': 'GET', 'description': 'Use filter=badgeIds with comma-separated badge IDs and read badgeDetails.badgeId and addTime. Only awarded matches return, so join results by badge ID.', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/inventories#Cloud_ListInventoryItems'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Badges'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_web_web_api_models_api_array_response_roblox_badges_api_badge_award_response import (
    RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse,
)


def _get_kwargs(
    user_id: str,
    *,
    badge_ids: list[int],
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_badge_ids = badge_ids

    params["badgeIds"] = json_badge_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://badges.roblox.com/v3/users/{user_id}/badges/awarded-dates".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse | None:
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges_awarded_dates"
)
def sync_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    badge_ids: list[int],
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse]:
    """Gets timestamps for when badges were awarded to a user.

     Batch form of awarded-date lookup with a maximum number of badge ids per request.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        badge_ids (list[int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        badge_ids=badge_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges_awarded_dates"
)
def sync(
    user_id: str,
    *,
    client: AuthenticatedClient,
    badge_ids: list[int],
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse | None:
    """Gets timestamps for when badges were awarded to a user.

     Batch form of awarded-date lookup with a maximum number of badge ids per request.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        badge_ids (list[int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        badge_ids=badge_ids,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges_awarded_dates"
)
async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    badge_ids: list[int],
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse]:
    """Gets timestamps for when badges were awarded to a user.

     Batch form of awarded-date lookup with a maximum number of badge ids per request.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        badge_ids (list[int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        badge_ids=badge_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges_awarded_dates"
)
async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient,
    badge_ids: list[int],
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse | None:
    """Gets timestamps for when badges were awarded to a user.

     Batch form of awarded-date lookup with a maximum number of badge ids per request.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        badge_ids (list[int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiArrayResponseRobloxBadgesApiBadgeAwardResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            badge_ids=badge_ids,
        )
    ).parsed
