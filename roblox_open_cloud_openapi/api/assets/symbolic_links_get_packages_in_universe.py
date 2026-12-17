from http import HTTPStatus
from typing import TYPE_CHECKING, Any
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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.place:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.packages_api_sort_order import PackagesApiSortOrder
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    sort_order: PackagesApiSortOrder | Unset = PackagesApiSortOrder.VALUE_1,
    limit: int | Unset = 10,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_sort_order: int | Unset = UNSET
    if not isinstance(sort_order, Unset):
        json_sort_order = sort_order.value

    params["sortOrder"] = json_sort_order

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/packages-api/v1/universes/{universe_id}/packages".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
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
    sort_order: PackagesApiSortOrder | Unset = PackagesApiSortOrder.VALUE_1,
    limit: int | Unset = 10,
    cursor: str | Unset = UNSET,
) -> Response[Any]:
    """Gets all existing packages, which the current user can access (with UseView permission) in a
    universe.

     This endpoint guarantees that no redundant asset ids in one result, but same asset id can be
    included in the next page.
                It's because the backend keeps symbolic links of multiple places from a universe, so
    same asset ids can exist in a universe.

    Args:
        universe_id (int):
        sort_order (PackagesApiSortOrder | Unset):  Default: PackagesApiSortOrder.VALUE_1.
        limit (int | Unset):  Default: 10.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        sort_order=sort_order,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    sort_order: PackagesApiSortOrder | Unset = PackagesApiSortOrder.VALUE_1,
    limit: int | Unset = 10,
    cursor: str | Unset = UNSET,
) -> Response[Any]:
    """Gets all existing packages, which the current user can access (with UseView permission) in a
    universe.

     This endpoint guarantees that no redundant asset ids in one result, but same asset id can be
    included in the next page.
                It's because the backend keeps symbolic links of multiple places from a universe, so
    same asset ids can exist in a universe.

    Args:
        universe_id (int):
        sort_order (PackagesApiSortOrder | Unset):  Default: PackagesApiSortOrder.VALUE_1.
        limit (int | Unset):  Default: 10.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        sort_order=sort_order,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
