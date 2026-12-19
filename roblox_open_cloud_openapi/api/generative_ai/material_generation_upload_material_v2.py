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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'asset-generation:write', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Generative AI'}
"""


from ...models.upload_material_async_request import UploadMaterialAsyncRequest
from ...models.upload_material_async_response import UploadMaterialAsyncResponse
from ...types import Unset


def _get_kwargs(
    *,
    body: UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/material-generation/v2/upload-material-async",
    }

    if isinstance(body, UploadMaterialAsyncRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, UploadMaterialAsyncRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, UploadMaterialAsyncRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, UploadMaterialAsyncRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> UploadMaterialAsyncResponse | None:
    if response.status_code == 200:
        response_200 = UploadMaterialAsyncResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = UploadMaterialAsyncResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = UploadMaterialAsyncResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = UploadMaterialAsyncResponse.from_dict(response.json())

        return response_403

    if response.status_code == 429:
        response_429 = UploadMaterialAsyncResponse.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = UploadMaterialAsyncResponse.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = UploadMaterialAsyncResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[UploadMaterialAsyncResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | Unset = UNSET,
) -> Response[UploadMaterialAsyncResponse]:
    """Uploads a material asynchronously

    Args:
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UploadMaterialAsyncResponse]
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
    body: UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | Unset = UNSET,
) -> UploadMaterialAsyncResponse | None:
    """Uploads a material asynchronously

    Args:
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UploadMaterialAsyncResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | Unset = UNSET,
) -> Response[UploadMaterialAsyncResponse]:
    """Uploads a material asynchronously

    Args:
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[UploadMaterialAsyncResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | UploadMaterialAsyncRequest
    | Unset = UNSET,
) -> UploadMaterialAsyncResponse | None:
    """Uploads a material asynchronously

    Args:
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation
        body (UploadMaterialAsyncRequest | Unset): Request of
            Roblox.MaterialVariants.MaterialGenerationService.Operations.UploadMaterialAsyncOperation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        UploadMaterialAsyncResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
