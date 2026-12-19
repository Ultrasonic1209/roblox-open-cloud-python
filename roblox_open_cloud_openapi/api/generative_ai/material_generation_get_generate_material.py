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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 600}}, 'x-roblox-scopes': [{'name': 'asset-generation:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Generative AI'}
"""


from ...models.get_generate_material_operation_response import GetGenerateMaterialOperationResponse
from ...models.get_generate_material_request import GetGenerateMaterialRequest
from ...types import Unset


def _get_kwargs(
    *,
    body: GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/material-generation/v2/get-generated-material",
    }

    if isinstance(body, GetGenerateMaterialRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, GetGenerateMaterialRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, GetGenerateMaterialRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, GetGenerateMaterialRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetGenerateMaterialOperationResponse | None:
    if response.status_code == 200:
        response_200 = GetGenerateMaterialOperationResponse.from_dict(response.text)

        return response_200

    if response.status_code == 400:
        response_400 = GetGenerateMaterialOperationResponse.from_dict(response.text)

        return response_400

    if response.status_code == 401:
        response_401 = GetGenerateMaterialOperationResponse.from_dict(response.text)

        return response_401

    if response.status_code == 403:
        response_403 = GetGenerateMaterialOperationResponse.from_dict(response.text)

        return response_403

    if response.status_code == 429:
        response_429 = GetGenerateMaterialOperationResponse.from_dict(response.text)

        return response_429

    if response.status_code == 500:
        response_500 = GetGenerateMaterialOperationResponse.from_dict(response.text)

        return response_500

    if response.status_code == 503:
        response_503 = GetGenerateMaterialOperationResponse.from_dict(response.text)

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetGenerateMaterialOperationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | Unset = UNSET,
) -> Response[GetGenerateMaterialOperationResponse]:
    """
    Args:
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetGenerateMaterialOperationResponse]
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
    body: GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | Unset = UNSET,
) -> GetGenerateMaterialOperationResponse | None:
    """
    Args:
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetGenerateMaterialOperationResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | Unset = UNSET,
) -> Response[GetGenerateMaterialOperationResponse]:
    """
    Args:
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetGenerateMaterialOperationResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | GetGenerateMaterialRequest
    | Unset = UNSET,
) -> GetGenerateMaterialOperationResponse | None:
    """
    Args:
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response
        body (GetGenerateMaterialRequest | Unset): The request response

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetGenerateMaterialOperationResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
