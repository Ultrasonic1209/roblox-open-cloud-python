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
{'x-roblox-scopes': [{'name': 'user.user-notification:read', 'description': 'Required to list scheduled notifications.'}], 'x-roblox-stability': 'STABLE', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Notifications'}
"""


from ...models.list_scheduled_notifications_response import ListScheduledNotificationsResponse
from ...types import Unset


def _get_kwargs(
    *,
    filter_: str,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["filter"] = filter_

    params["pageSize"] = page_size

    params["pageToken"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/notifications",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListScheduledNotificationsResponse | None:
    if response.status_code == 200:
        response_200 = ListScheduledNotificationsResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListScheduledNotificationsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    filter_: str,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListScheduledNotificationsResponse]:
    """List Scheduled Notifications

     Lists scheduled experience notifications for a user in a universe. Every request must include the
    `filter` query parameter in the URL. Pass one URL-encoded expression containing `universe`, `user`,
    and exactly one `state`.

    Request URL: `GET /cloud/v2/notifications?filter=<URL-encoded filter>`

    In Roblox Studio, call `HttpService:UrlEncode(filter)` and append the result after `?filter=` before
    calling `HttpService:RequestAsync()`. For the Studio workflow, see [Experience
    Notifications](https://create.roblox.com/docs/production/promotion/experience-notifications).

    For the next page, send the same `filter` and set `pageToken` to the `nextPageToken` from the
    previous response.

    Args:
        filter_ (str):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListScheduledNotificationsResponse]
    """

    kwargs = _get_kwargs(
        filter_=filter_,
        page_size=page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    filter_: str,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListScheduledNotificationsResponse | None:
    """List Scheduled Notifications

     Lists scheduled experience notifications for a user in a universe. Every request must include the
    `filter` query parameter in the URL. Pass one URL-encoded expression containing `universe`, `user`,
    and exactly one `state`.

    Request URL: `GET /cloud/v2/notifications?filter=<URL-encoded filter>`

    In Roblox Studio, call `HttpService:UrlEncode(filter)` and append the result after `?filter=` before
    calling `HttpService:RequestAsync()`. For the Studio workflow, see [Experience
    Notifications](https://create.roblox.com/docs/production/promotion/experience-notifications).

    For the next page, send the same `filter` and set `pageToken` to the `nextPageToken` from the
    previous response.

    Args:
        filter_ (str):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListScheduledNotificationsResponse
    """

    return sync_detailed(
        client=client,
        filter_=filter_,
        page_size=page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    filter_: str,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[ListScheduledNotificationsResponse]:
    """List Scheduled Notifications

     Lists scheduled experience notifications for a user in a universe. Every request must include the
    `filter` query parameter in the URL. Pass one URL-encoded expression containing `universe`, `user`,
    and exactly one `state`.

    Request URL: `GET /cloud/v2/notifications?filter=<URL-encoded filter>`

    In Roblox Studio, call `HttpService:UrlEncode(filter)` and append the result after `?filter=` before
    calling `HttpService:RequestAsync()`. For the Studio workflow, see [Experience
    Notifications](https://create.roblox.com/docs/production/promotion/experience-notifications).

    For the next page, send the same `filter` and set `pageToken` to the `nextPageToken` from the
    previous response.

    Args:
        filter_ (str):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListScheduledNotificationsResponse]
    """

    kwargs = _get_kwargs(
        filter_=filter_,
        page_size=page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    filter_: str,
    page_size: int | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> ListScheduledNotificationsResponse | None:
    """List Scheduled Notifications

     Lists scheduled experience notifications for a user in a universe. Every request must include the
    `filter` query parameter in the URL. Pass one URL-encoded expression containing `universe`, `user`,
    and exactly one `state`.

    Request URL: `GET /cloud/v2/notifications?filter=<URL-encoded filter>`

    In Roblox Studio, call `HttpService:UrlEncode(filter)` and append the result after `?filter=` before
    calling `HttpService:RequestAsync()`. For the Studio workflow, see [Experience
    Notifications](https://create.roblox.com/docs/production/promotion/experience-notifications).

    For the next page, send the same `filter` and set `pageToken` to the `nextPageToken` from the
    previous response.

    Args:
        filter_ (str):
        page_size (int | Unset):
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListScheduledNotificationsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            filter_=filter_,
            page_size=page_size,
            page_token=page_token,
        )
    ).parsed
