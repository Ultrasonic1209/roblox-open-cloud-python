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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'feedback:write', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Interactions'}
"""


from ...models.create_review_request import CreateReviewRequest


def _get_kwargs(
    asset_id: int,
    *,
    body: CreateReviewRequest | CreateReviewRequest | CreateReviewRequest | CreateReviewRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{asset_id}/reviews".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
    }

    if isinstance(body, CreateReviewRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CreateReviewRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateReviewRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CreateReviewRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 201:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 429:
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
    asset_id: int,
    *,
    client: AuthenticatedClient,
    body: CreateReviewRequest | CreateReviewRequest | CreateReviewRequest | CreateReviewRequest | Unset = UNSET,
) -> Response[Any]:
    """Submit review controller for
    PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

    Args:
        asset_id (int):
        body (CreateReviewRequest): Represents request model for create review endpoint
        body (CreateReviewRequest): Represents request model for create review endpoint
        body (CreateReviewRequest): Represents request model for create review endpoint
        body (CreateReviewRequest): Represents request model for create review endpoint

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    asset_id: int,
    *,
    client: AuthenticatedClient,
    body: CreateReviewRequest | CreateReviewRequest | CreateReviewRequest | CreateReviewRequest | Unset = UNSET,
) -> Response[Any]:
    """Submit review controller for
    PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

    Args:
        asset_id (int):
        body (CreateReviewRequest): Represents request model for create review endpoint
        body (CreateReviewRequest): Represents request model for create review endpoint
        body (CreateReviewRequest): Represents request model for create review endpoint
        body (CreateReviewRequest): Represents request model for create review endpoint

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
