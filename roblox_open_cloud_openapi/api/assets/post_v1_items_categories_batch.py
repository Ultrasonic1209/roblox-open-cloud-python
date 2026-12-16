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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.roblox_item_configuration_api_models_request_batch_get_item_categories_request import (
    RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest,
)
from ...models.roblox_item_configuration_api_models_response_batch_get_item_categories_response import (
    RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse,
)


def _get_kwargs(
    *,
    body: RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://itemconfiguration.roblox.com/v1/items/categories/batch",
    }

    if isinstance(body, RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse | None:
    if response.status_code == 200:
        response_200 = RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 408:
        response_408 = cast(Any, None)
        return response_408

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | Unset = UNSET,
) -> Response[Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse]:
    """Gets the category of each item, resolved against the same category hierarchy as GET
    v1/items/categories.
    Targets that are not assets or bundles are ignored.

    Args:
        body (RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest): Request model
            for POST v1/items/categories/batch.
        body (RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest): Request model
            for POST v1/items/categories/batch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse]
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
    body: RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | Unset = UNSET,
) -> Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse | None:
    """Gets the category of each item, resolved against the same category hierarchy as GET
    v1/items/categories.
    Targets that are not assets or bundles are ignored.

    Args:
        body (RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest): Request model
            for POST v1/items/categories/batch.
        body (RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest): Request model
            for POST v1/items/categories/batch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | Unset = UNSET,
) -> Response[Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse]:
    """Gets the category of each item, resolved against the same category hierarchy as GET
    v1/items/categories.
    Targets that are not assets or bundles are ignored.

    Args:
        body (RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest): Request model
            for POST v1/items/categories/batch.
        body (RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest): Request model
            for POST v1/items/categories/batch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest
    | Unset = UNSET,
) -> Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse | None:
    """Gets the category of each item, resolved against the same category hierarchy as GET
    v1/items/categories.
    Targets that are not assets or bundles are ignored.

    Args:
        body (RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest): Request model
            for POST v1/items/categories/batch.
        body (RobloxItemConfigurationApiModelsRequestBatchGetItemCategoriesRequest): Request model
            for POST v1/items/categories/batch.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxItemConfigurationApiModelsResponseBatchGetItemCategoriesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
