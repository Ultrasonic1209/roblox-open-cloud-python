from http import HTTPStatus
from typing import TYPE_CHECKING, Any, cast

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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


from ...models.get_v1_messages_message_tab import GetV1MessagesMessageTab
from ...models.roblox_private_messages_api_models_get_messages_response import (
    RobloxPrivateMessagesApiModelsGetMessagesResponse,
)
from ...types import Unset


def _get_kwargs(
    *,
    page_number: int | Unset = 0,
    page_size: int | Unset = 20,
    message_tab: GetV1MessagesMessageTab | Unset = GetV1MessagesMessageTab.INBOX,
    page_token: str | Unset = UNSET,
    use_cursor: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["pageNumber"] = page_number

    params["pageSize"] = page_size

    json_message_tab: str | Unset = UNSET
    if not isinstance(message_tab, Unset):
        json_message_tab = message_tab.value

    params["messageTab"] = json_message_tab

    params["pageToken"] = page_token

    params["useCursor"] = use_cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://privatemessages.roblox.com/v1/messages",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxPrivateMessagesApiModelsGetMessagesResponse | None:
    if response.status_code == 200:
        response_200 = RobloxPrivateMessagesApiModelsGetMessagesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxPrivateMessagesApiModelsGetMessagesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    page_number: int | Unset = 0,
    page_size: int | Unset = 20,
    message_tab: GetV1MessagesMessageTab | Unset = GetV1MessagesMessageTab.INBOX,
    page_token: str | Unset = UNSET,
    use_cursor: bool | Unset = False,
) -> Response[Any | RobloxPrivateMessagesApiModelsGetMessagesResponse]:
    """Gets a user's messages.

    Args:
        page_number (int | Unset):  Default: 0.
        page_size (int | Unset):  Default: 20.
        message_tab (GetV1MessagesMessageTab | Unset):  Default: GetV1MessagesMessageTab.INBOX.
        page_token (str | Unset):
        use_cursor (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxPrivateMessagesApiModelsGetMessagesResponse]
    """

    kwargs = _get_kwargs(
        page_number=page_number,
        page_size=page_size,
        message_tab=message_tab,
        page_token=page_token,
        use_cursor=use_cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    page_number: int | Unset = 0,
    page_size: int | Unset = 20,
    message_tab: GetV1MessagesMessageTab | Unset = GetV1MessagesMessageTab.INBOX,
    page_token: str | Unset = UNSET,
    use_cursor: bool | Unset = False,
) -> Any | RobloxPrivateMessagesApiModelsGetMessagesResponse | None:
    """Gets a user's messages.

    Args:
        page_number (int | Unset):  Default: 0.
        page_size (int | Unset):  Default: 20.
        message_tab (GetV1MessagesMessageTab | Unset):  Default: GetV1MessagesMessageTab.INBOX.
        page_token (str | Unset):
        use_cursor (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxPrivateMessagesApiModelsGetMessagesResponse
    """

    return sync_detailed(
        client=client,
        page_number=page_number,
        page_size=page_size,
        message_tab=message_tab,
        page_token=page_token,
        use_cursor=use_cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    page_number: int | Unset = 0,
    page_size: int | Unset = 20,
    message_tab: GetV1MessagesMessageTab | Unset = GetV1MessagesMessageTab.INBOX,
    page_token: str | Unset = UNSET,
    use_cursor: bool | Unset = False,
) -> Response[Any | RobloxPrivateMessagesApiModelsGetMessagesResponse]:
    """Gets a user's messages.

    Args:
        page_number (int | Unset):  Default: 0.
        page_size (int | Unset):  Default: 20.
        message_tab (GetV1MessagesMessageTab | Unset):  Default: GetV1MessagesMessageTab.INBOX.
        page_token (str | Unset):
        use_cursor (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxPrivateMessagesApiModelsGetMessagesResponse]
    """

    kwargs = _get_kwargs(
        page_number=page_number,
        page_size=page_size,
        message_tab=message_tab,
        page_token=page_token,
        use_cursor=use_cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    page_number: int | Unset = 0,
    page_size: int | Unset = 20,
    message_tab: GetV1MessagesMessageTab | Unset = GetV1MessagesMessageTab.INBOX,
    page_token: str | Unset = UNSET,
    use_cursor: bool | Unset = False,
) -> Any | RobloxPrivateMessagesApiModelsGetMessagesResponse | None:
    """Gets a user's messages.

    Args:
        page_number (int | Unset):  Default: 0.
        page_size (int | Unset):  Default: 20.
        message_tab (GetV1MessagesMessageTab | Unset):  Default: GetV1MessagesMessageTab.INBOX.
        page_token (str | Unset):
        use_cursor (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxPrivateMessagesApiModelsGetMessagesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            page_number=page_number,
            page_size=page_size,
            message_tab=message_tab,
            page_token=page_token,
            use_cursor=use_cursor,
        )
    ).parsed
