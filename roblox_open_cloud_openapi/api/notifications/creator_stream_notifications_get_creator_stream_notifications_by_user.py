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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 120}}, 'x-roblox-scopes': [{'name': 'user.creator-notification:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Notifications'}
"""


from ...models.creator_notification_streams_api_error_response import CreatorNotificationStreamsApiErrorResponse
from ...models.get_creator_stream_notifications_by_user_response import GetCreatorStreamNotificationsByUserResponse
from ...types import Unset


def _get_kwargs(
    user_id: int,
    *,
    notification_channel: int,
    gte_created_time: int | Unset = UNSET,
    count: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    full_refresh: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["notificationChannel"] = notification_channel

    params["gte-created-time"] = gte_created_time

    params["count"] = count

    params["cursor"] = cursor

    params["full-refresh"] = full_refresh

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/creator-notifications/v1/creator-stream-notifications/users/{user_id}/notifications".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse | None:
    if response.status_code == 200:
        response_200 = GetCreatorStreamNotificationsByUserResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = CreatorNotificationStreamsApiErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CreatorNotificationStreamsApiErrorResponse.from_dict(response.json())

        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    notification_channel: int,
    gte_created_time: int | Unset = UNSET,
    count: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    full_refresh: bool | Unset = UNSET,
) -> Response[CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse]:
    """Gets creator notifications for a user.

    Args:
        user_id (int):
        notification_channel (int):
        gte_created_time (int | Unset):
        count (int | Unset):
        cursor (str | Unset):
        full_refresh (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        notification_channel=notification_channel,
        gte_created_time=gte_created_time,
        count=count,
        cursor=cursor,
        full_refresh=full_refresh,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: int,
    *,
    client: AuthenticatedClient,
    notification_channel: int,
    gte_created_time: int | Unset = UNSET,
    count: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    full_refresh: bool | Unset = UNSET,
) -> CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse | None:
    """Gets creator notifications for a user.

    Args:
        user_id (int):
        notification_channel (int):
        gte_created_time (int | Unset):
        count (int | Unset):
        cursor (str | Unset):
        full_refresh (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        notification_channel=notification_channel,
        gte_created_time=gte_created_time,
        count=count,
        cursor=cursor,
        full_refresh=full_refresh,
    ).parsed


async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    notification_channel: int,
    gte_created_time: int | Unset = UNSET,
    count: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    full_refresh: bool | Unset = UNSET,
) -> Response[CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse]:
    """Gets creator notifications for a user.

    Args:
        user_id (int):
        notification_channel (int):
        gte_created_time (int | Unset):
        count (int | Unset):
        cursor (str | Unset):
        full_refresh (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        notification_channel=notification_channel,
        gte_created_time=gte_created_time,
        count=count,
        cursor=cursor,
        full_refresh=full_refresh,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient,
    notification_channel: int,
    gte_created_time: int | Unset = UNSET,
    count: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    full_refresh: bool | Unset = UNSET,
) -> CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse | None:
    """Gets creator notifications for a user.

    Args:
        user_id (int):
        notification_channel (int):
        gte_created_time (int | Unset):
        count (int | Unset):
        cursor (str | Unset):
        full_refresh (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatorNotificationStreamsApiErrorResponse | GetCreatorStreamNotificationsByUserResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            notification_channel=notification_channel,
            gte_created_time=gte_created_time,
            count=count,
            cursor=cursor,
            full_refresh=full_refresh,
        )
    ).parsed
