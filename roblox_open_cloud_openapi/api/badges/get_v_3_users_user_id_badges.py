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
{'x-roblox-recommended-alternatives': [{'url': 'https://apis.roblox.com/cloud/v2/users/{userId}/inventory-items', 'httpMethod': 'GET', 'description': 'Filter with badges=true and follow nextPageToken. Results expose badgeDetails.badgeId and addTime, but omit full badge metadata and statistics.', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/inventories#Cloud_ListInventoryItems'}], 'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Badges'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.get_v3_users_user_id_badges_limit import GetV3UsersUserIdBadgesLimit
from ...models.get_v3_users_user_id_badges_sort_order import GetV3UsersUserIdBadgesSortOrder
from ...models.roblox_web_web_api_models_api_page_response_roblox_badges_api_get_badges_by_user_response import (
    RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse,
)
from ...types import Unset


def _get_kwargs(
    user_id: str,
    *,
    limit: GetV3UsersUserIdBadgesLimit | Unset = GetV3UsersUserIdBadgesLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV3UsersUserIdBadgesSortOrder | Unset = GetV3UsersUserIdBadgesSortOrder.ASC,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_limit: int | Unset = UNSET
    if not isinstance(limit, Unset):
        json_limit = limit.value

    params["limit"] = json_limit

    params["cursor"] = cursor

    json_sort_order: str | Unset = UNSET
    if not isinstance(sort_order, Unset):
        json_sort_order = sort_order.value

    params["sortOrder"] = json_sort_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://badges.roblox.com/v3/users/{user_id}/badges".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse | None:
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges"
)
def sync_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    limit: GetV3UsersUserIdBadgesLimit | Unset = GetV3UsersUserIdBadgesLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV3UsersUserIdBadgesSortOrder | Unset = GetV3UsersUserIdBadgesSortOrder.ASC,
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse]:
    """Gets a list of badges a user has been awarded.

     Respects inventory privacy settings when evaluating which awarded badges are visible.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        limit (GetV3UsersUserIdBadgesLimit | Unset):  Default:
            GetV3UsersUserIdBadgesLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV3UsersUserIdBadgesSortOrder | Unset):  Default:
            GetV3UsersUserIdBadgesSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges"
)
def sync(
    user_id: str,
    *,
    client: AuthenticatedClient,
    limit: GetV3UsersUserIdBadgesLimit | Unset = GetV3UsersUserIdBadgesLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV3UsersUserIdBadgesSortOrder | Unset = GetV3UsersUserIdBadgesSortOrder.ASC,
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse | None:
    """Gets a list of badges a user has been awarded.

     Respects inventory privacy settings when evaluating which awarded badges are visible.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        limit (GetV3UsersUserIdBadgesLimit | Unset):  Default:
            GetV3UsersUserIdBadgesLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV3UsersUserIdBadgesSortOrder | Unset):  Default:
            GetV3UsersUserIdBadgesSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges"
)
async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    limit: GetV3UsersUserIdBadgesLimit | Unset = GetV3UsersUserIdBadgesLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV3UsersUserIdBadgesSortOrder | Unset = GetV3UsersUserIdBadgesSortOrder.ASC,
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse]:
    """Gets a list of badges a user has been awarded.

     Respects inventory privacy settings when evaluating which awarded badges are visible.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        limit (GetV3UsersUserIdBadgesLimit | Unset):  Default:
            GetV3UsersUserIdBadgesLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV3UsersUserIdBadgesSortOrder | Unset):  Default:
            GetV3UsersUserIdBadgesSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/badges#badges_get_v3_users__userId__badges"
)
async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient,
    limit: GetV3UsersUserIdBadgesLimit | Unset = GetV3UsersUserIdBadgesLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV3UsersUserIdBadgesSortOrder | Unset = GetV3UsersUserIdBadgesSortOrder.ASC,
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse | None:
    """Gets a list of badges a user has been awarded.

     Respects inventory privacy settings when evaluating which awarded badges are visible.

    Args:
        user_id (str): A scoped Roblox user identifier of the form
            `U{codecVersion}.{base64UrlId}`, where `base64UrlId` is the unpadded base64url encoding of
            17 bytes (1-byte domain type, 8-byte domain ID, 8-byte effective user ID). Example:
            U1.AQAAAAAAAAcaAAAAAAAAAAE.
        limit (GetV3UsersUserIdBadgesLimit | Unset):  Default:
            GetV3UsersUserIdBadgesLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV3UsersUserIdBadgesSortOrder | Unset):  Default:
            GetV3UsersUserIdBadgesSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiPageResponseRobloxBadgesApiGetBadgesByUserResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            limit=limit,
            cursor=cursor,
            sort_order=sort_order,
        )
    ).parsed
