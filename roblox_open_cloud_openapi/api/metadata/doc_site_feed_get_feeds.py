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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'creator-hub:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Metadata'}
"""


from ...models.get_feeds_response import GetFeedsResponse
from ...types import Unset


def _get_kwargs(
    *,
    surface_type: str | Unset = UNSET,
    feed_types: str | Unset = "",
    per_page: int | Unset = 0,
    page: int | Unset = 1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["surfaceType"] = surface_type

    params["feedTypes"] = feed_types

    params["perPage"] = per_page

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/doc-site/v2/feeds",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | GetFeedsResponse | None:
    if response.status_code == 200:
        response_200 = GetFeedsResponse.from_dict(response.json())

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
) -> Response[Any | GetFeedsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    surface_type: str | Unset = UNSET,
    feed_types: str | Unset = "",
    per_page: int | Unset = 0,
    page: int | Unset = 1,
) -> Response[Any | GetFeedsResponse]:
    """Returns mixed content feeds for a surface.

     Supports pagination and optional feed type filters for the doc site.

    Args:
        surface_type (str | Unset):
        feed_types (str | Unset):  Default: ''.
        per_page (int | Unset):  Default: 0.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetFeedsResponse]
    """

    kwargs = _get_kwargs(
        surface_type=surface_type,
        feed_types=feed_types,
        per_page=per_page,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    surface_type: str | Unset = UNSET,
    feed_types: str | Unset = "",
    per_page: int | Unset = 0,
    page: int | Unset = 1,
) -> Any | GetFeedsResponse | None:
    """Returns mixed content feeds for a surface.

     Supports pagination and optional feed type filters for the doc site.

    Args:
        surface_type (str | Unset):
        feed_types (str | Unset):  Default: ''.
        per_page (int | Unset):  Default: 0.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetFeedsResponse
    """

    return sync_detailed(
        client=client,
        surface_type=surface_type,
        feed_types=feed_types,
        per_page=per_page,
        page=page,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    surface_type: str | Unset = UNSET,
    feed_types: str | Unset = "",
    per_page: int | Unset = 0,
    page: int | Unset = 1,
) -> Response[Any | GetFeedsResponse]:
    """Returns mixed content feeds for a surface.

     Supports pagination and optional feed type filters for the doc site.

    Args:
        surface_type (str | Unset):
        feed_types (str | Unset):  Default: ''.
        per_page (int | Unset):  Default: 0.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | GetFeedsResponse]
    """

    kwargs = _get_kwargs(
        surface_type=surface_type,
        feed_types=feed_types,
        per_page=per_page,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    surface_type: str | Unset = UNSET,
    feed_types: str | Unset = "",
    per_page: int | Unset = 0,
    page: int | Unset = 1,
) -> Any | GetFeedsResponse | None:
    """Returns mixed content feeds for a surface.

     Supports pagination and optional feed type filters for the doc site.

    Args:
        surface_type (str | Unset):
        feed_types (str | Unset):  Default: ''.
        per_page (int | Unset):  Default: 0.
        page (int | Unset):  Default: 1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | GetFeedsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            surface_type=surface_type,
            feed_types=feed_types,
            per_page=per_page,
            page=page,
        )
    ).parsed
