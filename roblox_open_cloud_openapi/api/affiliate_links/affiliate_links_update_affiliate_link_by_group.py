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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'share-link:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Affiliate Links'}
"""


from ...models.affiliate_links_api_error_response import AffiliateLinksApiErrorResponse
from ...models.update_affiliate_link_request import UpdateAffiliateLinkRequest
from ...models.update_affiliate_link_response import UpdateAffiliateLinkResponse


def _get_kwargs(
    group_id: int,
    *,
    body: UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/affiliate-links/v1/groups/{group_id}/links".format(
            group_id=quote(str(group_id), safe=""),
        ),
    }

    if isinstance(body, UpdateAffiliateLinkRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, UpdateAffiliateLinkRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, UpdateAffiliateLinkRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, UpdateAffiliateLinkRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse | None:
    if response.status_code == 200:
        response_200 = UpdateAffiliateLinkResponse.from_dict(response.json())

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
) -> Response[AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse]:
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
    body: UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | Unset = UNSET,
) -> Response[AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse]:
    """Update an existing affiliate link by Group

    Args:
        group_id (int):
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | Unset = UNSET,
) -> AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse | None:
    """Update an existing affiliate link by Group

    Args:
        group_id (int):
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | Unset = UNSET,
) -> Response[AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse]:
    """Update an existing affiliate link by Group

    Args:
        group_id (int):
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    body: UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | UpdateAffiliateLinkRequest
    | Unset = UNSET,
) -> AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse | None:
    """Update an existing affiliate link by Group

    Args:
        group_id (int):
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe
        body (UpdateAffiliateLinkRequest): Request object in the put body to update Affiliate
            Link.
            Currently only allowing changes in campaign name and universe

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AffiliateLinksApiErrorResponse | UpdateAffiliateLinkResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            body=body,
        )
    ).parsed
