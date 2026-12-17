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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'asset-permissions:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.can_publish_request import CanPublishRequest
from ...models.can_publish_response import CanPublishResponse
from ...types import Unset


def _get_kwargs(
    *,
    body: CanPublishRequest | CanPublishRequest | CanPublishRequest | CanPublishRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/packages-api/v1/canPublish",
    }

    if isinstance(body, CanPublishRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CanPublishRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CanPublishRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CanPublishRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> CanPublishResponse | None:
    if response.status_code == 200:
        response_200 = CanPublishResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[CanPublishResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CanPublishRequest | CanPublishRequest | CanPublishRequest | CanPublishRequest | Unset = UNSET,
) -> Response[CanPublishResponse]:
    """Check whether the user can publish an asset that contains the assetIds (textures/meshes) as
    dependencies.

    Args:
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CanPublishResponse]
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
    body: CanPublishRequest | CanPublishRequest | CanPublishRequest | CanPublishRequest | Unset = UNSET,
) -> CanPublishResponse | None:
    """Check whether the user can publish an asset that contains the assetIds (textures/meshes) as
    dependencies.

    Args:
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CanPublishResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CanPublishRequest | CanPublishRequest | CanPublishRequest | CanPublishRequest | Unset = UNSET,
) -> Response[CanPublishResponse]:
    """Check whether the user can publish an asset that contains the assetIds (textures/meshes) as
    dependencies.

    Args:
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CanPublishResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CanPublishRequest | CanPublishRequest | CanPublishRequest | CanPublishRequest | Unset = UNSET,
) -> CanPublishResponse | None:
    """Check whether the user can publish an asset that contains the assetIds (textures/meshes) as
    dependencies.

    Args:
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):
        body (CanPublishRequest | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CanPublishResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
