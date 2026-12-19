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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}}, 'x-roblox-scopes': [{'name': 'user.creator-notification:write'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Notifications'}
"""


from ...models.creator_notification_streams_api_error_response import CreatorNotificationStreamsApiErrorResponse
from ...models.notification_channel_request import NotificationChannelRequest


def _get_kwargs(
    user_id: int,
    *,
    body: NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/creator-notifications/v1/creator-stream-notifications/users/{user_id}/notifications".format(
            user_id=quote(str(user_id), safe=""),
        ),
    }

    if isinstance(body, NotificationChannelRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, NotificationChannelRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, NotificationChannelRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, NotificationChannelRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CreatorNotificationStreamsApiErrorResponse | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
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
) -> Response[Any | CreatorNotificationStreamsApiErrorResponse]:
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
    body: NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | Unset = UNSET,
) -> Response[Any | CreatorNotificationStreamsApiErrorResponse]:
    """Marks all notifications in a channel as read.

    Args:
        user_id (int):
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreatorNotificationStreamsApiErrorResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | Unset = UNSET,
) -> Any | CreatorNotificationStreamsApiErrorResponse | None:
    """Marks all notifications in a channel as read.

    Args:
        user_id (int):
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreatorNotificationStreamsApiErrorResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | Unset = UNSET,
) -> Response[Any | CreatorNotificationStreamsApiErrorResponse]:
    """Marks all notifications in a channel as read.

    Args:
        user_id (int):
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreatorNotificationStreamsApiErrorResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | NotificationChannelRequest
    | Unset = UNSET,
) -> Any | CreatorNotificationStreamsApiErrorResponse | None:
    """Marks all notifications in a channel as read.

    Args:
        user_id (int):
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.
        body (NotificationChannelRequest): Request for marking all notifications in a channel as
            read.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreatorNotificationStreamsApiErrorResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            body=body,
        )
    ).parsed
