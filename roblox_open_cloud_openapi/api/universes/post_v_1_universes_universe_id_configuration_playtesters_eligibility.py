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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.roblox_api_develop_models_playtester_eligibility_response import (
    RobloxApiDevelopModelsPlaytesterEligibilityResponse,
)
from ...models.roblox_api_develop_models_playtesters_request import RobloxApiDevelopModelsPlaytestersRequest


def _get_kwargs(
    universe_id: int,
    *,
    body: RobloxApiDevelopModelsPlaytestersRequest | RobloxApiDevelopModelsPlaytestersRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://develop.roblox.com/v1/universes/{universe_id}/configuration/playtesters/eligibility".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    if isinstance(body, RobloxApiDevelopModelsPlaytestersRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxApiDevelopModelsPlaytestersRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse | None:
    if response.status_code == 200:
        response_200 = RobloxApiDevelopModelsPlaytesterEligibilityResponse.from_dict(response.json())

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
) -> Response[Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsPlaytestersRequest | RobloxApiDevelopModelsPlaytestersRequest | Unset = UNSET,
) -> Response[Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse]:
    """Check whether each candidate user can currently be added as a private playtester.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsPlaytestersRequest): Request model for adding or removing
            playtesters.
        body (RobloxApiDevelopModelsPlaytestersRequest): Request model for adding or removing
            playtesters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsPlaytestersRequest | RobloxApiDevelopModelsPlaytestersRequest | Unset = UNSET,
) -> Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse | None:
    """Check whether each candidate user can currently be added as a private playtester.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsPlaytestersRequest): Request model for adding or removing
            playtesters.
        body (RobloxApiDevelopModelsPlaytestersRequest): Request model for adding or removing
            playtesters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsPlaytestersRequest | RobloxApiDevelopModelsPlaytestersRequest | Unset = UNSET,
) -> Response[Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse]:
    """Check whether each candidate user can currently be added as a private playtester.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsPlaytestersRequest): Request model for adding or removing
            playtesters.
        body (RobloxApiDevelopModelsPlaytestersRequest): Request model for adding or removing
            playtesters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsPlaytestersRequest | RobloxApiDevelopModelsPlaytestersRequest | Unset = UNSET,
) -> Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse | None:
    """Check whether each candidate user can currently be added as a private playtester.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsPlaytestersRequest): Request model for adding or removing
            playtesters.
        body (RobloxApiDevelopModelsPlaytestersRequest): Request model for adding or removing
            playtesters.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiDevelopModelsPlaytesterEligibilityResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            body=body,
        )
    ).parsed
