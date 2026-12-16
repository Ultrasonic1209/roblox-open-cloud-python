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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 120}}, 'x-roblox-scopes': [{'name': 'universe.commerce-product:write', 'targetResourceSpecifier': 'experiences', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Commerce'}
"""


from ...models.commerce_api_models_requests_create_commerce_product_request import (
    CommerceApiModelsRequestsCreateCommerceProductRequest,
)
from ...models.commerce_api_models_responses_create_commerce_product_response import (
    CommerceApiModelsResponsesCreateCommerceProductResponse,
)
from ...models.commerce_api_models_responses_error_response import CommerceApiModelsResponsesErrorResponse
from ...types import Unset


def _get_kwargs(
    experience_id: int,
    *,
    body: CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/commerce/v1/experiences/{experience_id}/commerce-products".format(
            experience_id=quote(str(experience_id), safe=""),
        ),
    }

    if isinstance(body, CommerceApiModelsRequestsCreateCommerceProductRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CommerceApiModelsRequestsCreateCommerceProductRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CommerceApiModelsRequestsCreateCommerceProductRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CommerceApiModelsRequestsCreateCommerceProductRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse | None:
    if response.status_code == 201:
        response_201 = CommerceApiModelsResponsesCreateCommerceProductResponse.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = CommerceApiModelsResponsesErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    body: CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | Unset = UNSET,
) -> Response[CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse]:
    """Create a commerce product for an experience.

    Args:
        experience_id (int):
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    body: CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | Unset = UNSET,
) -> CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse | None:
    """Create a commerce product for an experience.

    Args:
        experience_id (int):
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse
    """

    return sync_detailed(
        experience_id=experience_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    body: CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | Unset = UNSET,
) -> Response[CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse]:
    """Create a commerce product for an experience.

    Args:
        experience_id (int):
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    experience_id: int,
    *,
    client: AuthenticatedClient,
    body: CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | CommerceApiModelsRequestsCreateCommerceProductRequest
    | Unset = UNSET,
) -> CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse | None:
    """Create a commerce product for an experience.

    Args:
        experience_id (int):
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.
        body (CommerceApiModelsRequestsCreateCommerceProductRequest | Unset): The request model
            for the CreateCommerceProduct operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommerceApiModelsResponsesCreateCommerceProductResponse | CommerceApiModelsResponsesErrorResponse
    """

    return (
        await asyncio_detailed(
            experience_id=experience_id,
            client=client,
            body=body,
        )
    ).parsed
