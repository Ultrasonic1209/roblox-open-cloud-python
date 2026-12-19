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


from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 600}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 600}}, 'x-roblox-scopes': [{'name': 'universe:read', 'targetResourceSpecifier': ''}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.status import Status
from ...models.v1_beta_1_get_age_recommendation_response import V1Beta1GetAgeRecommendationResponse
from ...models.v1_beta_1_get_age_recommendations_request import V1Beta1GetAgeRecommendationsRequest
from ...types import Unset


def _get_kwargs(
    *,
    body: V1Beta1GetAgeRecommendationsRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/experience-guidelines-api/experience-guidelines/get-age-recommendation",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Status | V1Beta1GetAgeRecommendationResponse:
    if response.status_code == 200:
        response_200 = V1Beta1GetAgeRecommendationResponse.from_dict(response.json())

        return response_200

    response_default = Status.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Status | V1Beta1GetAgeRecommendationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: V1Beta1GetAgeRecommendationsRequest | Unset = UNSET,
) -> Response[Status | V1Beta1GetAgeRecommendationResponse]:
    """Gets the age recommendation for an experience.

    Args:
        body (V1Beta1GetAgeRecommendationsRequest | Unset): The request to get age
            recommendations.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Status | V1Beta1GetAgeRecommendationResponse]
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
    body: V1Beta1GetAgeRecommendationsRequest | Unset = UNSET,
) -> Status | V1Beta1GetAgeRecommendationResponse | None:
    """Gets the age recommendation for an experience.

    Args:
        body (V1Beta1GetAgeRecommendationsRequest | Unset): The request to get age
            recommendations.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Status | V1Beta1GetAgeRecommendationResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: V1Beta1GetAgeRecommendationsRequest | Unset = UNSET,
) -> Response[Status | V1Beta1GetAgeRecommendationResponse]:
    """Gets the age recommendation for an experience.

    Args:
        body (V1Beta1GetAgeRecommendationsRequest | Unset): The request to get age
            recommendations.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Status | V1Beta1GetAgeRecommendationResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: V1Beta1GetAgeRecommendationsRequest | Unset = UNSET,
) -> Status | V1Beta1GetAgeRecommendationResponse | None:
    """Gets the age recommendation for an experience.

    Args:
        body (V1Beta1GetAgeRecommendationsRequest | Unset): The request to get age
            recommendations.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Status | V1Beta1GetAgeRecommendationResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
