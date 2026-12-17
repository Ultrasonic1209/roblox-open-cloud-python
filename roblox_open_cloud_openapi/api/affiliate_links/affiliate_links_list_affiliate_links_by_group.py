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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'share-link:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Affiliate Links'}
"""


from ...models.affiliate_links_api_error_response import AffiliateLinksApiErrorResponse
from ...models.list_affiliate_links_response import ListAffiliateLinksResponse
from ...models.sort_order import SortOrder
from ...types import Unset


def _get_kwargs(
    group_id: int,
    *,
    max_page_size: int | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["maxPageSize"] = max_page_size

    json_sort_order: str | Unset = UNSET
    if not isinstance(sort_order, Unset):
        json_sort_order = sort_order.value

    params["sortOrder"] = json_sort_order

    params["pageToken"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/affiliate-links/v1/groups/{group_id}/links".format(
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse | None:
    if response.status_code == 200:
        response_200 = ListAffiliateLinksResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = AffiliateLinksApiErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = AffiliateLinksApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = AffiliateLinksApiErrorResponse.from_dict(response.json())

        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse]:
    """List the links for the given request owned by group : paginated

    Args:
        group_id (int):
        max_page_size (int | Unset):
        sort_order (SortOrder | Unset): A set of sort orders that pagination support
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        max_page_size=max_page_size,
        sort_order=sort_order,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse | None:
    """List the links for the given request owned by group : paginated

    Args:
        group_id (int):
        max_page_size (int | Unset):
        sort_order (SortOrder | Unset): A set of sort orders that pagination support
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        max_page_size=max_page_size,
        sort_order=sort_order,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> Response[AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse]:
    """List the links for the given request owned by group : paginated

    Args:
        group_id (int):
        max_page_size (int | Unset):
        sort_order (SortOrder | Unset): A set of sort orders that pagination support
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        max_page_size=max_page_size,
        sort_order=sort_order,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    max_page_size: int | Unset = UNSET,
    sort_order: SortOrder | Unset = UNSET,
    page_token: str | Unset = UNSET,
) -> AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse | None:
    """List the links for the given request owned by group : paginated

    Args:
        group_id (int):
        max_page_size (int | Unset):
        sort_order (SortOrder | Unset): A set of sort orders that pagination support
        page_token (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AffiliateLinksApiErrorResponse | ListAffiliateLinksResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            max_page_size=max_page_size,
            sort_order=sort_order,
            page_token=page_token,
        )
    ).parsed
