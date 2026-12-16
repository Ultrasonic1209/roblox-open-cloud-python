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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 500}}, 'x-roblox-scopes': [{'name': 'legacy-universe.badge:write', 'targetResourceSpecifier': ''}, {'name': 'legacy-universe.badge:manage-and-spend-robux', 'targetResourceSpecifier': ''}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Badges', 'x-roblox-alternative-for': [{'httpMethod': 'PATCH', 'path': '/v1/badges/{badgeId}', 'hostname': 'badges.roblox.com'}]}
"""


from ...models.roblox_badges_api_update_badge_request import RobloxBadgesApiUpdateBadgeRequest
from ...models.roblox_web_web_api_api_empty_response_model import RobloxWebWebAPIApiEmptyResponseModel


def _get_kwargs(
    badge_id: int,
    *,
    body: RobloxBadgesApiUpdateBadgeRequest | RobloxBadgesApiUpdateBadgeRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/legacy-badges/v1/badges/{badge_id}".format(
            badge_id=quote(str(badge_id), safe=""),
        ),
    }

    if isinstance(body, RobloxBadgesApiUpdateBadgeRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxBadgesApiUpdateBadgeRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIApiEmptyResponseModel.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    badge_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxBadgesApiUpdateBadgeRequest | RobloxBadgesApiUpdateBadgeRequest | Unset = UNSET,
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    """Updates badge configuration.

     Managers may change enabled state, name, and description when authorized for the badge.

    Args:
        badge_id (int):
        body (RobloxBadgesApiUpdateBadgeRequest): A request model used for updating badge
            information.
        body (RobloxBadgesApiUpdateBadgeRequest): A request model used for updating badge
            information.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIApiEmptyResponseModel]
    """

    kwargs = _get_kwargs(
        badge_id=badge_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    badge_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxBadgesApiUpdateBadgeRequest | RobloxBadgesApiUpdateBadgeRequest | Unset = UNSET,
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    """Updates badge configuration.

     Managers may change enabled state, name, and description when authorized for the badge.

    Args:
        badge_id (int):
        body (RobloxBadgesApiUpdateBadgeRequest): A request model used for updating badge
            information.
        body (RobloxBadgesApiUpdateBadgeRequest): A request model used for updating badge
            information.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIApiEmptyResponseModel
    """

    return sync_detailed(
        badge_id=badge_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    badge_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxBadgesApiUpdateBadgeRequest | RobloxBadgesApiUpdateBadgeRequest | Unset = UNSET,
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    """Updates badge configuration.

     Managers may change enabled state, name, and description when authorized for the badge.

    Args:
        badge_id (int):
        body (RobloxBadgesApiUpdateBadgeRequest): A request model used for updating badge
            information.
        body (RobloxBadgesApiUpdateBadgeRequest): A request model used for updating badge
            information.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIApiEmptyResponseModel]
    """

    kwargs = _get_kwargs(
        badge_id=badge_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    badge_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxBadgesApiUpdateBadgeRequest | RobloxBadgesApiUpdateBadgeRequest | Unset = UNSET,
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    """Updates badge configuration.

     Managers may change enabled state, name, and description when authorized for the badge.

    Args:
        badge_id (int):
        body (RobloxBadgesApiUpdateBadgeRequest): A request model used for updating badge
            information.
        body (RobloxBadgesApiUpdateBadgeRequest): A request model used for updating badge
            information.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIApiEmptyResponseModel
    """

    return (
        await asyncio_detailed(
            badge_id=badge_id,
            client=client,
            body=body,
        )
    ).parsed
