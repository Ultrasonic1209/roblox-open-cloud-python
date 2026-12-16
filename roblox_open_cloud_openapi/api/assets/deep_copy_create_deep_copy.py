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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 10}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'creator-store-product:write', 'targetResourceSpecifier': ''}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.create_deep_copy_request import CreateDeepCopyRequest
from ...models.create_deep_copy_response import CreateDeepCopyResponse
from ...models.creator_asset_tooling_api_operation_error_response import CreatorAssetToolingApiOperationErrorResponse
from ...types import Unset


def _get_kwargs(
    *,
    body: CreateDeepCopyRequest | CreateDeepCopyRequest | CreateDeepCopyRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/creator-asset-tooling-api/v1/deep-copy",
    }

    if isinstance(body, CreateDeepCopyRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateDeepCopyRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CreateDeepCopyRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse | None:
    if response.status_code == 200:
        response_200 = CreateDeepCopyResponse.from_dict(response.text)

        return response_200

    if response.status_code == 400:
        response_400 = CreatorAssetToolingApiOperationErrorResponse.from_dict(response.text)

        return response_400

    if response.status_code == 409:
        response_409 = CreateDeepCopyResponse.from_dict(response.text)

        return response_409

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDeepCopyRequest | CreateDeepCopyRequest | CreateDeepCopyRequest | Unset = UNSET,
) -> Response[CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse]:
    """Creates a deep copy of an asset.

    Args:
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse]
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
    body: CreateDeepCopyRequest | CreateDeepCopyRequest | CreateDeepCopyRequest | Unset = UNSET,
) -> CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse | None:
    """Creates a deep copy of an asset.

    Args:
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateDeepCopyRequest | CreateDeepCopyRequest | CreateDeepCopyRequest | Unset = UNSET,
) -> Response[CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse]:
    """Creates a deep copy of an asset.

    Args:
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateDeepCopyRequest | CreateDeepCopyRequest | CreateDeepCopyRequest | Unset = UNSET,
) -> CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse | None:
    """Creates a deep copy of an asset.

    Args:
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.
        body (CreateDeepCopyRequest | Unset): Request model for creating a deep copy.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateDeepCopyResponse | CreatorAssetToolingApiOperationErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
