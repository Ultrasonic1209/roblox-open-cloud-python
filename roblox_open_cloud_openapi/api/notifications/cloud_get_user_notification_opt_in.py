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


from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response

"""
{'x-roblox-scopes': [{'name': 'user.user-notification:read', 'description': 'Required to check whether a user is opted in to receive notifications.'}], 'x-roblox-stability': 'STABLE', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Notifications'}
"""


from ...models.user_notification_opt_in_response import UserNotificationOptInResponse


def _get_kwargs(
    *,
    user: str,
    universe: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["user"] = user

    params["universe"] = universe

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/notification-opt-in",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UserNotificationOptInResponse | None:
    if response.status_code == 200:
        response_200 = UserNotificationOptInResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UserNotificationOptInResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    user: str,
    universe: str,
) -> Response[UserNotificationOptInResponse]:
    """Get User Notification Opt-In

     Reports whether the user is opted in to receive notifications for the universe. Creating a
    notification can still fail because of opt-out, rate limits, moderation, or delivery policy.

    Args:
        user (str):
        universe (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UserNotificationOptInResponse]
    """

    kwargs = _get_kwargs(
        user=user,
        universe=universe,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    user: str,
    universe: str,
) -> UserNotificationOptInResponse | None:
    """Get User Notification Opt-In

     Reports whether the user is opted in to receive notifications for the universe. Creating a
    notification can still fail because of opt-out, rate limits, moderation, or delivery policy.

    Args:
        user (str):
        universe (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UserNotificationOptInResponse
    """

    return sync_detailed(
        client=client,
        user=user,
        universe=universe,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    user: str,
    universe: str,
) -> Response[UserNotificationOptInResponse]:
    """Get User Notification Opt-In

     Reports whether the user is opted in to receive notifications for the universe. Creating a
    notification can still fail because of opt-out, rate limits, moderation, or delivery policy.

    Args:
        user (str):
        universe (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UserNotificationOptInResponse]
    """

    kwargs = _get_kwargs(
        user=user,
        universe=universe,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    user: str,
    universe: str,
) -> UserNotificationOptInResponse | None:
    """Get User Notification Opt-In

     Reports whether the user is opted in to receive notifications for the universe. Creating a
    notification can still fail because of opt-out, rate limits, moderation, or delivery policy.

    Args:
        user (str):
        universe (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UserNotificationOptInResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            user=user,
            universe=universe,
        )
    ).parsed
