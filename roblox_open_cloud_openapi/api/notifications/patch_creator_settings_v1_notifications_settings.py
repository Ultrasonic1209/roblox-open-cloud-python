from http import HTTPStatus
from typing import TYPE_CHECKING, Any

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


from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}}, 'x-roblox-scopes': [{'name': 'user.notification-preference:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Notifications'}
"""


from ...models.status import Status
from ...models.update_creator_notification_settings_request import UpdateCreatorNotificationSettingsRequest
from ...models.update_creator_notification_settings_response import UpdateCreatorNotificationSettingsResponse
from ...types import Unset


def _get_kwargs(
    *,
    body: UpdateCreatorNotificationSettingsRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/creator-settings/v1/notifications/settings",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Status | UpdateCreatorNotificationSettingsResponse:
    if response.status_code == 200:
        response_200 = UpdateCreatorNotificationSettingsResponse.from_dict(response.json())

        return response_200

    response_default = Status.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Status | UpdateCreatorNotificationSettingsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: UpdateCreatorNotificationSettingsRequest | Unset = UNSET,
) -> Response[Status | UpdateCreatorNotificationSettingsResponse]:
    """Update the Creator Notification preferences for the given user.

    Args:
        body (UpdateCreatorNotificationSettingsRequest | Unset): Request object to update Creator
            Notifications settings from Creator Hub.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Status | UpdateCreatorNotificationSettingsResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: UpdateCreatorNotificationSettingsRequest | Unset = UNSET,
) -> Status | UpdateCreatorNotificationSettingsResponse | None:
    """Update the Creator Notification preferences for the given user.

    Args:
        body (UpdateCreatorNotificationSettingsRequest | Unset): Request object to update Creator
            Notifications settings from Creator Hub.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Status | UpdateCreatorNotificationSettingsResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: UpdateCreatorNotificationSettingsRequest | Unset = UNSET,
) -> Response[Status | UpdateCreatorNotificationSettingsResponse]:
    """Update the Creator Notification preferences for the given user.

    Args:
        body (UpdateCreatorNotificationSettingsRequest | Unset): Request object to update Creator
            Notifications settings from Creator Hub.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Status | UpdateCreatorNotificationSettingsResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: UpdateCreatorNotificationSettingsRequest | Unset = UNSET,
) -> Status | UpdateCreatorNotificationSettingsResponse | None:
    """Update the Creator Notification preferences for the given user.

    Args:
        body (UpdateCreatorNotificationSettingsRequest | Unset): Request object to update Creator
            Notifications settings from Creator Hub.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Status | UpdateCreatorNotificationSettingsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
