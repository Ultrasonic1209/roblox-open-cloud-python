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


from ...models.commerce_api_models_requests_update_commerce_product_status_request import (
    CommerceApiModelsRequestsUpdateCommerceProductStatusRequest,
)
from ...models.commerce_api_models_responses_error_response import CommerceApiModelsResponsesErrorResponse
from ...models.commerce_api_models_responses_update_commerce_product_response import (
    CommerceApiModelsResponsesUpdateCommerceProductResponse,
)
from ...types import Unset


def _get_kwargs(
    experience_id: int,
    commerce_product_id: str,
    *,
    body: CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/commerce/v1/experiences/{experience_id}/commerce-products/{commerce_product_id}/status".format(
            experience_id=quote(str(experience_id), safe=""),
            commerce_product_id=quote(str(commerce_product_id), safe=""),
        ),
    }

    if isinstance(body, CommerceApiModelsRequestsUpdateCommerceProductStatusRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CommerceApiModelsRequestsUpdateCommerceProductStatusRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CommerceApiModelsRequestsUpdateCommerceProductStatusRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CommerceApiModelsRequestsUpdateCommerceProductStatusRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse | None:
    if response.status_code == 204:
        response_204 = CommerceApiModelsResponsesUpdateCommerceProductResponse.from_dict(response.json())

        return response_204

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
) -> Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    experience_id: int,
    commerce_product_id: str,
    *,
    client: AuthenticatedClient,
    body: CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | Unset = UNSET,
) -> Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse]:
    """Update the status of a commerce product for an experience.

    Args:
        experience_id (int):
        commerce_product_id (str):
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        commerce_product_id=commerce_product_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    experience_id: int,
    commerce_product_id: str,
    *,
    client: AuthenticatedClient,
    body: CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | Unset = UNSET,
) -> CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse | None:
    """Update the status of a commerce product for an experience.

    Args:
        experience_id (int):
        commerce_product_id (str):
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse
    """

    return sync_detailed(
        experience_id=experience_id,
        commerce_product_id=commerce_product_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    experience_id: int,
    commerce_product_id: str,
    *,
    client: AuthenticatedClient,
    body: CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | Unset = UNSET,
) -> Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse]:
    """Update the status of a commerce product for an experience.

    Args:
        experience_id (int):
        commerce_product_id (str):
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse]
    """

    kwargs = _get_kwargs(
        experience_id=experience_id,
        commerce_product_id=commerce_product_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    experience_id: int,
    commerce_product_id: str,
    *,
    client: AuthenticatedClient,
    body: CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | CommerceApiModelsRequestsUpdateCommerceProductStatusRequest
    | Unset = UNSET,
) -> CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse | None:
    """Update the status of a commerce product for an experience.

    Args:
        experience_id (int):
        commerce_product_id (str):
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.
        body (CommerceApiModelsRequestsUpdateCommerceProductStatusRequest | Unset): The request
            model for the UpdateCommerceProductStatus operation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommerceApiModelsResponsesErrorResponse | CommerceApiModelsResponsesUpdateCommerceProductResponse
    """

    return (
        await asyncio_detailed(
            experience_id=experience_id,
            commerce_product_id=commerce_product_id,
            client=client,
            body=body,
        )
    ).parsed
