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


from ...models.roblox_private_messages_api_models_batch_messages_request import (
    RobloxPrivateMessagesApiModelsBatchMessagesRequest,
)
from ...models.roblox_private_messages_api_models_batch_messages_response import (
    RobloxPrivateMessagesApiModelsBatchMessagesResponse,
)


def _get_kwargs(
    *,
    body: RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://privatemessages.roblox.com/v1/messages/mark-read",
    }

    if isinstance(body, RobloxPrivateMessagesApiModelsBatchMessagesRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxPrivateMessagesApiModelsBatchMessagesRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse | None:
    if response.status_code == 200:
        response_200 = RobloxPrivateMessagesApiModelsBatchMessagesResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | Unset = UNSET,
) -> Response[Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse]:
    """Marks a batch of messages as read.

    Args:
        body (RobloxPrivateMessagesApiModelsBatchMessagesRequest):
        body (RobloxPrivateMessagesApiModelsBatchMessagesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse]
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
    body: RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | Unset = UNSET,
) -> Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse | None:
    """Marks a batch of messages as read.

    Args:
        body (RobloxPrivateMessagesApiModelsBatchMessagesRequest):
        body (RobloxPrivateMessagesApiModelsBatchMessagesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | Unset = UNSET,
) -> Response[Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse]:
    """Marks a batch of messages as read.

    Args:
        body (RobloxPrivateMessagesApiModelsBatchMessagesRequest):
        body (RobloxPrivateMessagesApiModelsBatchMessagesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | RobloxPrivateMessagesApiModelsBatchMessagesRequest
    | Unset = UNSET,
) -> Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse | None:
    """Marks a batch of messages as read.

    Args:
        body (RobloxPrivateMessagesApiModelsBatchMessagesRequest):
        body (RobloxPrivateMessagesApiModelsBatchMessagesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxPrivateMessagesApiModelsBatchMessagesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
