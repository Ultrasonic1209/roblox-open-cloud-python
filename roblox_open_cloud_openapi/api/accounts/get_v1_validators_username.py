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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


import datetime

from ...models.roblox_authentication_api_models_recommended_username_response import (
    RobloxAuthenticationApiModelsRecommendedUsernameResponse,
)


def _get_kwargs(
    *,
    username: str,
    birth_day: datetime.datetime,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["Username"] = username

    json_birth_day = birth_day.isoformat()
    params["BirthDay"] = json_birth_day

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://auth.roblox.com/v1/validators/username",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RobloxAuthenticationApiModelsRecommendedUsernameResponse | None:
    if response.status_code == 200:
        response_200 = RobloxAuthenticationApiModelsRecommendedUsernameResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RobloxAuthenticationApiModelsRecommendedUsernameResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    username: str,
    birth_day: datetime.datetime,
) -> Response[RobloxAuthenticationApiModelsRecommendedUsernameResponse]:
    """Tries to get a valid username if the current username is taken

    Args:
        username (str):
        birth_day (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxAuthenticationApiModelsRecommendedUsernameResponse]
    """

    kwargs = _get_kwargs(
        username=username,
        birth_day=birth_day,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    username: str,
    birth_day: datetime.datetime,
) -> RobloxAuthenticationApiModelsRecommendedUsernameResponse | None:
    """Tries to get a valid username if the current username is taken

    Args:
        username (str):
        birth_day (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxAuthenticationApiModelsRecommendedUsernameResponse
    """

    return sync_detailed(
        client=client,
        username=username,
        birth_day=birth_day,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    username: str,
    birth_day: datetime.datetime,
) -> Response[RobloxAuthenticationApiModelsRecommendedUsernameResponse]:
    """Tries to get a valid username if the current username is taken

    Args:
        username (str):
        birth_day (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxAuthenticationApiModelsRecommendedUsernameResponse]
    """

    kwargs = _get_kwargs(
        username=username,
        birth_day=birth_day,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    username: str,
    birth_day: datetime.datetime,
) -> RobloxAuthenticationApiModelsRecommendedUsernameResponse | None:
    """Tries to get a valid username if the current username is taken

    Args:
        username (str):
        birth_day (datetime.datetime):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxAuthenticationApiModelsRecommendedUsernameResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            username=username,
            birth_day=birth_day,
        )
    ).parsed
