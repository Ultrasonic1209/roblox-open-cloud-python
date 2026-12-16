from http import HTTPStatus
from typing import TYPE_CHECKING, Any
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
{'x-roblox-rate-limits': {'description': 'User Restrictions are subject to the additional rate limits, applied per universe\n\n* Get User Restriction: 50 req/s\n* List User Restrictions: 50 req/s\n* Update User Restrictions: 10 req/s\n* List User Restriction Logs: 50 req/s\n\nAdditionally, we impose the following rate limit for the same user within a universe:\n\n* Update User Restriction: 10 req/5 min\n\nFor example, Update User Restriction may not be called for user 123 more than ten times every five minutes.\nThis is distinct from a rate limit of one call per 30 seconds, since it allows for occasional bursts of activity.', 'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 150}, 'perOauth2Authorization': {'period': 'SECOND', 'maxInPeriod': 30}}, 'x-roblox-stability': 'BETA', 'x-roblox-scopes': [{'name': 'universe.user-restriction:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Bans and blocks'}
"""


from ...models.roblox_open_cloud_cloud_v2_list_user_restriction_logs_response import (
    RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse,
)
from ...types import Unset


def _get_kwargs(
    universe_id: str,
    *,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["maxPageSize"] = max_page_size

    params["pageToken"] = page_token

    params["filter"] = filter_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/universes/{universe_id}/user-restrictions:listLogs".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse | None:
    if response.status_code == 200:
        response_200 = RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> Response[RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse]:
    """List User Restriction Logs

     List changes to UserRestriction resources within a given universe.
    This includes both universe-level and place-level restrictions.

    For universe-level restriction logs, the `place` field will be empty.

    Args:
        universe_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse | None:
    """List User Restriction Logs

     List changes to UserRestriction resources within a given universe.
    This includes both universe-level and place-level restrictions.

    For universe-level restriction logs, the `place` field will be empty.

    Args:
        universe_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> Response[RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse]:
    """List User Restriction Logs

     List changes to UserRestriction resources within a given universe.
    This includes both universe-level and place-level restrictions.

    For universe-level restriction logs, the `place` field will be empty.

    Args:
        universe_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        max_page_size=max_page_size,
        page_token=page_token,
        filter_=filter_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
    filter_: str | Unset = UNSET,
) -> RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse | None:
    """List User Restriction Logs

     List changes to UserRestriction resources within a given universe.
    This includes both universe-level and place-level restrictions.

    For universe-level restriction logs, the `place` field will be empty.

    Args:
        universe_id (str):
        max_page_size (int | Unset):
        page_token (str | Unset):
        filter_ (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxOpenCloudCloudV2ListUserRestrictionLogsResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            max_page_size=max_page_size,
            page_token=page_token,
            filter_=filter_,
        )
    ).parsed
