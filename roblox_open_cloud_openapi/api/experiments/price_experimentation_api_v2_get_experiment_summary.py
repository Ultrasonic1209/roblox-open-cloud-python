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
from ...types import Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.managed-pricing:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Experiments'}
"""


from uuid import UUID

from ...models.get_experiment_summary_response import GetExperimentSummaryResponse
from ...models.price_experimentation_api_error_response import PriceExperimentationApiErrorResponse


def _get_kwargs(
    universe_id: int,
    experiment_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/price-experimentation-api/v2/universes/{universe_id}/experiments/{experiment_id}/summary".format(
            universe_id=quote(str(universe_id), safe=""),
            experiment_id=quote(str(experiment_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse | None:
    if response.status_code == 200:
        response_200 = GetExperimentSummaryResponse.from_dict(response.json())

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
) -> Response[GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse]:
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
) -> Response[GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse]:
    """Returns a result summary for an experiment.

    Args:
        universe_id (int):
        experiment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        experiment_id=experiment_id,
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
) -> GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse | None:
    """Returns a result summary for an experiment.

    Args:
        universe_id (int):
        experiment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        experiment_id=experiment_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    experiment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse]:
    """Returns a result summary for an experiment.

    Args:
        universe_id (int):
        experiment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        experiment_id=experiment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    experiment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse | None:
    """Returns a result summary for an experiment.

    Args:
        universe_id (int):
        experiment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetExperimentSummaryResponse | PriceExperimentationApiErrorResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            experiment_id=experiment_id,
            client=client,
        )
    ).parsed
