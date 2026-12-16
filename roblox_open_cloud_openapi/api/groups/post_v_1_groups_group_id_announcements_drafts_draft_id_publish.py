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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 10}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 30}}, 'x-roblox-scopes': [{'name': 'group.announcement:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_groups_api_announcement_response_model import RobloxGroupsApiAnnouncementResponseModel


def _get_kwargs(
    group_id: int,
    draft_id: str,
    *,
    send_notifications: bool,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["sendNotifications"] = send_notifications

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/announcements/drafts/{draft_id}/publish".format(
            group_id=quote(str(group_id), safe=""),
            draft_id=quote(str(draft_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiAnnouncementResponseModel | None:
    if response.status_code == 200:
        response_200 = RobloxGroupsApiAnnouncementResponseModel.from_dict(response.json())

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

    if response.status_code == 405:
        response_405 = cast(Any, None)
        return response_405

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGroupsApiAnnouncementResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    draft_id: str,
    *,
    client: AuthenticatedClient,
    send_notifications: bool,
) -> Response[Any | RobloxGroupsApiAnnouncementResponseModel]:
    """Publishes a draft that the caller wrote, so that callers who can view the group's
    announcements can see it. The caller must be able to post announcements in the group. The
    text filter checks the text again. A draft cannot be published until moderation approves its
    image. Try again after the image is approved. Other callers' drafts return 403. An ID that
    does not exist or is not a draft returns 400. By default, members who turned on announcement
    notifications get a notification. Publishing is recorded in the group's audit log. Returns 405
    when announcements are not available for the group.

    Args:
        group_id (int):
        draft_id (str):
        send_notifications (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiAnnouncementResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        draft_id=draft_id,
        send_notifications=send_notifications,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    draft_id: str,
    *,
    client: AuthenticatedClient,
    send_notifications: bool,
) -> Any | RobloxGroupsApiAnnouncementResponseModel | None:
    """Publishes a draft that the caller wrote, so that callers who can view the group's
    announcements can see it. The caller must be able to post announcements in the group. The
    text filter checks the text again. A draft cannot be published until moderation approves its
    image. Try again after the image is approved. Other callers' drafts return 403. An ID that
    does not exist or is not a draft returns 400. By default, members who turned on announcement
    notifications get a notification. Publishing is recorded in the group's audit log. Returns 405
    when announcements are not available for the group.

    Args:
        group_id (int):
        draft_id (str):
        send_notifications (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiAnnouncementResponseModel
    """

    return sync_detailed(
        group_id=group_id,
        draft_id=draft_id,
        client=client,
        send_notifications=send_notifications,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    draft_id: str,
    *,
    client: AuthenticatedClient,
    send_notifications: bool,
) -> Response[Any | RobloxGroupsApiAnnouncementResponseModel]:
    """Publishes a draft that the caller wrote, so that callers who can view the group's
    announcements can see it. The caller must be able to post announcements in the group. The
    text filter checks the text again. A draft cannot be published until moderation approves its
    image. Try again after the image is approved. Other callers' drafts return 403. An ID that
    does not exist or is not a draft returns 400. By default, members who turned on announcement
    notifications get a notification. Publishing is recorded in the group's audit log. Returns 405
    when announcements are not available for the group.

    Args:
        group_id (int):
        draft_id (str):
        send_notifications (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiAnnouncementResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        draft_id=draft_id,
        send_notifications=send_notifications,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    draft_id: str,
    *,
    client: AuthenticatedClient,
    send_notifications: bool,
) -> Any | RobloxGroupsApiAnnouncementResponseModel | None:
    """Publishes a draft that the caller wrote, so that callers who can view the group's
    announcements can see it. The caller must be able to post announcements in the group. The
    text filter checks the text again. A draft cannot be published until moderation approves its
    image. Try again after the image is approved. Other callers' drafts return 403. An ID that
    does not exist or is not a draft returns 400. By default, members who turned on announcement
    notifications get a notification. Publishing is recorded in the group's audit log. Returns 405
    when announcements are not available for the group.

    Args:
        group_id (int):
        draft_id (str):
        send_notifications (bool):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiAnnouncementResponseModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            draft_id=draft_id,
            client=client,
            send_notifications=send_notifications,
        )
    ).parsed
