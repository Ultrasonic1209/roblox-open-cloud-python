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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 10}, 'perIpApiKeyOverride': {'period': 'SECOND', 'maxInPeriod': 20}}, 'x-roblox-scopes': [{'name': 'universe.managed-pricing:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Experiments'}
"""


from uuid import UUID

from ...models.list_experiment_product_details_response import ListExperimentProductDetailsResponse
from ...models.price_experimentation_api_error_response import PriceExperimentationApiErrorResponse
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    experiment_id: UUID,
    *,
    page_size: int | Unset = 50,
    page_token: str | Unset = "",
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["pageSize"] = page_size

    params["pageToken"] = page_token

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/price-experimentation-api/v2/universes/{universe_id}/experiments/{experiment_id}/product-details".format(
            universe_id=quote(str(universe_id), safe=""),
            experiment_id=quote(str(experiment_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse | None:
    if response.status_code == 200:
        response_200 = ListExperimentProductDetailsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PriceExperimentationApiErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = PriceExperimentationApiErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PriceExperimentationApiErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    experiment_id: UUID,
    *,
    client: AuthenticatedClient,
    page_size: int | Unset = 50,
    page_token: str | Unset = "",
) -> Response[ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse]:
    """Returns fully hydrated product details for an experiment,
    resolving legacy target IDs to actual product identifiers and enriching with metadata.

    Args:
        universe_id (int):
        experiment_id (UUID):
        page_size (int | Unset):  Default: 50.
        page_token (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        experiment_id=experiment_id,
        page_size=page_size,
        page_token=page_token,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    experiment_id: UUID,
    *,
    client: AuthenticatedClient,
    page_size: int | Unset = 50,
    page_token: str | Unset = "",
) -> ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse | None:
    """Returns fully hydrated product details for an experiment,
    resolving legacy target IDs to actual product identifiers and enriching with metadata.

    Args:
        universe_id (int):
        experiment_id (UUID):
        page_size (int | Unset):  Default: 50.
        page_token (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        experiment_id=experiment_id,
        client=client,
        page_size=page_size,
        page_token=page_token,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    experiment_id: UUID,
    *,
    client: AuthenticatedClient,
    page_size: int | Unset = 50,
    page_token: str | Unset = "",
) -> Response[ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse]:
    """Returns fully hydrated product details for an experiment,
    resolving legacy target IDs to actual product identifiers and enriching with metadata.

    Args:
        universe_id (int):
        experiment_id (UUID):
        page_size (int | Unset):  Default: 50.
        page_token (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        experiment_id=experiment_id,
        page_size=page_size,
        page_token=page_token,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    experiment_id: UUID,
    *,
    client: AuthenticatedClient,
    page_size: int | Unset = 50,
    page_token: str | Unset = "",
) -> ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse | None:
    """Returns fully hydrated product details for an experiment,
    resolving legacy target IDs to actual product identifiers and enriching with metadata.

    Args:
        universe_id (int):
        experiment_id (UUID):
        page_size (int | Unset):  Default: 50.
        page_token (str | Unset):  Default: ''.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ListExperimentProductDetailsResponse | PriceExperimentationApiErrorResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            experiment_id=experiment_id,
            client=client,
            page_size=page_size,
            page_token=page_token,
        )
    ).parsed
