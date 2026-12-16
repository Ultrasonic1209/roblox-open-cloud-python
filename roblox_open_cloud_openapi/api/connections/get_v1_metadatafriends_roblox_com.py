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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Connections'}
"""


from ...models.roblox_friends_api_models_response_friends_page_metadata_response import (
    RobloxFriendsApiModelsResponseFriendsPageMetadataResponse,
)
from ...types import Unset


def _get_kwargs(
    *,
    target_user_id: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["targetUserId"] = target_user_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://friends.roblox.com/v1/metadata#friends.roblox.com",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RobloxFriendsApiModelsResponseFriendsPageMetadataResponse | None:
    if response.status_code == 200:
        response_200 = RobloxFriendsApiModelsResponseFriendsPageMetadataResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RobloxFriendsApiModelsResponseFriendsPageMetadataResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    target_user_id: int | Unset = 0,
) -> Response[RobloxFriendsApiModelsResponseFriendsPageMetadataResponse]:
    """
    Args:
        target_user_id (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxFriendsApiModelsResponseFriendsPageMetadataResponse]
    """

    kwargs = _get_kwargs(
        target_user_id=target_user_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    target_user_id: int | Unset = 0,
) -> RobloxFriendsApiModelsResponseFriendsPageMetadataResponse | None:
    """
    Args:
        target_user_id (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxFriendsApiModelsResponseFriendsPageMetadataResponse
    """

    return sync_detailed(
        client=client,
        target_user_id=target_user_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    target_user_id: int | Unset = 0,
) -> Response[RobloxFriendsApiModelsResponseFriendsPageMetadataResponse]:
    """
    Args:
        target_user_id (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxFriendsApiModelsResponseFriendsPageMetadataResponse]
    """

    kwargs = _get_kwargs(
        target_user_id=target_user_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    target_user_id: int | Unset = 0,
) -> RobloxFriendsApiModelsResponseFriendsPageMetadataResponse | None:
    """
    Args:
        target_user_id (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxFriendsApiModelsResponseFriendsPageMetadataResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            target_user_id=target_user_id,
        )
    ).parsed
