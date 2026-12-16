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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Users'}
"""


from ...models.roblox_users_api_multi_get_by_username_request import RobloxUsersApiMultiGetByUsernameRequest
from ...models.roblox_web_web_api_models_api_array_response_roblox_users_api_multi_get_user_by_name_response import (
    RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse,
)


def _get_kwargs(
    *,
    body: RobloxUsersApiMultiGetByUsernameRequest | RobloxUsersApiMultiGetByUsernameRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://users.roblox.com/v1/usernames/users",
    }

    if isinstance(body, RobloxUsersApiMultiGetByUsernameRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxUsersApiMultiGetByUsernameRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse | None:
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxUsersApiMultiGetByUsernameRequest | RobloxUsersApiMultiGetByUsernameRequest | Unset = UNSET,
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse]:
    """Get users by usernames.

     This endpoint will also check previous usernames.
    Does not require X-CSRF-Token protection because this is essentially a get request but as a POST to
    avoid URI limits.

    Args:
        body (RobloxUsersApiMultiGetByUsernameRequest): Request model for getting users by
            usernames.
        body (RobloxUsersApiMultiGetByUsernameRequest): Request model for getting users by
            usernames.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse]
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
    body: RobloxUsersApiMultiGetByUsernameRequest | RobloxUsersApiMultiGetByUsernameRequest | Unset = UNSET,
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse | None:
    """Get users by usernames.

     This endpoint will also check previous usernames.
    Does not require X-CSRF-Token protection because this is essentially a get request but as a POST to
    avoid URI limits.

    Args:
        body (RobloxUsersApiMultiGetByUsernameRequest): Request model for getting users by
            usernames.
        body (RobloxUsersApiMultiGetByUsernameRequest): Request model for getting users by
            usernames.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxUsersApiMultiGetByUsernameRequest | RobloxUsersApiMultiGetByUsernameRequest | Unset = UNSET,
) -> Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse]:
    """Get users by usernames.

     This endpoint will also check previous usernames.
    Does not require X-CSRF-Token protection because this is essentially a get request but as a POST to
    avoid URI limits.

    Args:
        body (RobloxUsersApiMultiGetByUsernameRequest): Request model for getting users by
            usernames.
        body (RobloxUsersApiMultiGetByUsernameRequest): Request model for getting users by
            usernames.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RobloxUsersApiMultiGetByUsernameRequest | RobloxUsersApiMultiGetByUsernameRequest | Unset = UNSET,
) -> Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse | None:
    """Get users by usernames.

     This endpoint will also check previous usernames.
    Does not require X-CSRF-Token protection because this is essentially a get request but as a POST to
    avoid URI limits.

    Args:
        body (RobloxUsersApiMultiGetByUsernameRequest): Request model for getting users by
            usernames.
        body (RobloxUsersApiMultiGetByUsernameRequest): Request model for getting users by
            usernames.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiArrayResponseRobloxUsersApiMultiGetUserByNameResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
