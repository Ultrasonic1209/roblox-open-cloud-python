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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 600}}, 'x-roblox-scopes': [{'name': 'marketplace.look:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars'}
"""


from ...models.get_looks_by_curator_response import GetLooksByCuratorResponse
from ...types import Unset


def _get_kwargs(
    curator_group_id_string: str,
    look_type: str,
    *,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    is_previous: bool | Unset = UNSET,
    universe_id: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["isPrevious"] = is_previous

    params["universeId"] = universe_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/look-api/v1/groups/{curator_group_id_string}/looks/{look_type}".format(
            curator_group_id_string=quote(str(curator_group_id_string), safe=""),
            look_type=quote(str(look_type), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | GetLooksByCuratorResponse | None:
    if response.status_code == 200:
        response_200 = GetLooksByCuratorResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | GetLooksByCuratorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    curator_group_id_string: str,
    look_type: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    is_previous: bool | Unset = UNSET,
    universe_id: int | Unset = UNSET,
) -> Response[Any | GetLooksByCuratorResponse]:
    """Lists the looks of one type that a group created.

    Args:
        curator_group_id_string (str):
        look_type (str):
        limit (int | Unset):
        cursor (str | Unset):
        is_previous (bool | Unset):
        universe_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetLooksByCuratorResponse]
    """

    kwargs = _get_kwargs(
        curator_group_id_string=curator_group_id_string,
        look_type=look_type,
        limit=limit,
        cursor=cursor,
        is_previous=is_previous,
        universe_id=universe_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    curator_group_id_string: str,
    look_type: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    is_previous: bool | Unset = UNSET,
    universe_id: int | Unset = UNSET,
) -> Any | GetLooksByCuratorResponse | None:
    """Lists the looks of one type that a group created.

    Args:
        curator_group_id_string (str):
        look_type (str):
        limit (int | Unset):
        cursor (str | Unset):
        is_previous (bool | Unset):
        universe_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetLooksByCuratorResponse
    """

    return sync_detailed(
        curator_group_id_string=curator_group_id_string,
        look_type=look_type,
        client=client,
        limit=limit,
        cursor=cursor,
        is_previous=is_previous,
        universe_id=universe_id,
    ).parsed


async def asyncio_detailed(
    curator_group_id_string: str,
    look_type: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    is_previous: bool | Unset = UNSET,
    universe_id: int | Unset = UNSET,
) -> Response[Any | GetLooksByCuratorResponse]:
    """Lists the looks of one type that a group created.

    Args:
        curator_group_id_string (str):
        look_type (str):
        limit (int | Unset):
        cursor (str | Unset):
        is_previous (bool | Unset):
        universe_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetLooksByCuratorResponse]
    """

    kwargs = _get_kwargs(
        curator_group_id_string=curator_group_id_string,
        look_type=look_type,
        limit=limit,
        cursor=cursor,
        is_previous=is_previous,
        universe_id=universe_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    curator_group_id_string: str,
    look_type: str,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = UNSET,
    cursor: str | Unset = UNSET,
    is_previous: bool | Unset = UNSET,
    universe_id: int | Unset = UNSET,
) -> Any | GetLooksByCuratorResponse | None:
    """Lists the looks of one type that a group created.

    Args:
        curator_group_id_string (str):
        look_type (str):
        limit (int | Unset):
        cursor (str | Unset):
        is_previous (bool | Unset):
        universe_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetLooksByCuratorResponse
    """

    return (
        await asyncio_detailed(
            curator_group_id_string=curator_group_id_string,
            look_type=look_type,
            client=client,
            limit=limit,
            cursor=cursor,
            is_previous=is_previous,
            universe_id=universe_id,
        )
    ).parsed
