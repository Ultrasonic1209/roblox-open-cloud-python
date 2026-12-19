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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}}, 'x-roblox-scopes': [{'name': 'user.notification-preference:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Notifications'}
"""


from ...models.get_all_creator_notification_settings_request import GetAllCreatorNotificationSettingsRequest
from ...models.get_all_creator_notification_settings_response import GetAllCreatorNotificationSettingsResponse
from ...models.status import Status
from ...types import Unset


def _get_kwargs(
    *,
    body: GetAllCreatorNotificationSettingsRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/creator-settings/v1/notifications/settings",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetAllCreatorNotificationSettingsResponse | Status:
    if response.status_code == 200:
        response_200 = GetAllCreatorNotificationSettingsResponse.from_dict(response.json())

        return response_200

    response_default = Status.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetAllCreatorNotificationSettingsResponse | Status]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: GetAllCreatorNotificationSettingsRequest | Unset = UNSET,
) -> Response[GetAllCreatorNotificationSettingsResponse | Status]:
    """Get all Creator Notifications preferences organized by category and type.

    Args:
        body (GetAllCreatorNotificationSettingsRequest | Unset): Sendr notifications
            Request object to get all Creator Notifications settings from Creator Hub.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAllCreatorNotificationSettingsResponse | Status]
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
    body: GetAllCreatorNotificationSettingsRequest | Unset = UNSET,
) -> GetAllCreatorNotificationSettingsResponse | Status | None:
    """Get all Creator Notifications preferences organized by category and type.

    Args:
        body (GetAllCreatorNotificationSettingsRequest | Unset): Sendr notifications
            Request object to get all Creator Notifications settings from Creator Hub.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAllCreatorNotificationSettingsResponse | Status
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: GetAllCreatorNotificationSettingsRequest | Unset = UNSET,
) -> Response[GetAllCreatorNotificationSettingsResponse | Status]:
    """Get all Creator Notifications preferences organized by category and type.

    Args:
        body (GetAllCreatorNotificationSettingsRequest | Unset): Sendr notifications
            Request object to get all Creator Notifications settings from Creator Hub.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAllCreatorNotificationSettingsResponse | Status]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: GetAllCreatorNotificationSettingsRequest | Unset = UNSET,
) -> GetAllCreatorNotificationSettingsResponse | Status | None:
    """Get all Creator Notifications preferences organized by category and type.

    Args:
        body (GetAllCreatorNotificationSettingsRequest | Unset): Sendr notifications
            Request object to get all Creator Notifications settings from Creator Hub.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAllCreatorNotificationSettingsResponse | Status
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
