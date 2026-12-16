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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe.thumbnail:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Thumbnail Personalization'}
"""


from ...models.find_personalized_configs_response import FindPersonalizedConfigsResponse
from ...models.personalized_config_status import PersonalizedConfigStatus
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    status: PersonalizedConfigStatus,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_status = status.value
    params["status"] = json_status

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/thumbnail-personalization-api/v1/universes/{universe_id}/personalization".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | FindPersonalizedConfigsResponse | str | None:
    if response.status_code == 200:
        response_200 = FindPersonalizedConfigsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(str, response.json())
        return response_400

    if response.status_code == 401:
        response_401 = cast(str, response.json())
        return response_401

    if response.status_code == 403:
        response_403 = cast(str, response.json())
        return response_403

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | FindPersonalizedConfigsResponse | str]:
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
    status: PersonalizedConfigStatus,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[Any | FindPersonalizedConfigsResponse | str]:
    """Gets a page of thumbnail personalization configurations for a universe.

    Args:
        universe_id (int):
        status (PersonalizedConfigStatus): The lifecycle status of a thumbnail personalization
            configuration.
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FindPersonalizedConfigsResponse | str]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        status=status,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    status: PersonalizedConfigStatus,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Any | FindPersonalizedConfigsResponse | str | None:
    """Gets a page of thumbnail personalization configurations for a universe.

    Args:
        universe_id (int):
        status (PersonalizedConfigStatus): The lifecycle status of a thumbnail personalization
            configuration.
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FindPersonalizedConfigsResponse | str
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        status=status,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    status: PersonalizedConfigStatus,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[Any | FindPersonalizedConfigsResponse | str]:
    """Gets a page of thumbnail personalization configurations for a universe.

    Args:
        universe_id (int):
        status (PersonalizedConfigStatus): The lifecycle status of a thumbnail personalization
            configuration.
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | FindPersonalizedConfigsResponse | str]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        status=status,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    status: PersonalizedConfigStatus,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Any | FindPersonalizedConfigsResponse | str | None:
    """Gets a page of thumbnail personalization configurations for a universe.

    Args:
        universe_id (int):
        status (PersonalizedConfigStatus): The lifecycle status of a thumbnail personalization
            configuration.
        limit (int | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | FindPersonalizedConfigsResponse | str
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            status=status,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
