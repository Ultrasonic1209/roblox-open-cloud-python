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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe.publish-eligibility:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.batch_get_universe_publish_eligibility_request import BatchGetUniversePublishEligibilityRequest
from ...models.batch_get_universe_publish_eligibility_response import BatchGetUniversePublishEligibilityResponse
from ...models.core_content_api_error_response import CoreContentApiErrorResponse


def _get_kwargs(
    *,
    body: BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/core-content/v1/universe-eligibility/batch",
    }

    if isinstance(body, BatchGetUniversePublishEligibilityRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, BatchGetUniversePublishEligibilityRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, BatchGetUniversePublishEligibilityRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, BatchGetUniversePublishEligibilityRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse | None:
    if response.status_code == 200:
        response_200 = BatchGetUniversePublishEligibilityResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = CoreContentApiErrorResponse.from_dict(response.json())

        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | Unset = UNSET,
) -> Response[BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse]:
    """Batch get the eligibility status of multiple universes.

    Args:
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse]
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
    body: BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | Unset = UNSET,
) -> BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse | None:
    """Batch get the eligibility status of multiple universes.

    Args:
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | Unset = UNSET,
) -> Response[BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse]:
    """Batch get the eligibility status of multiple universes.

    Args:
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | BatchGetUniversePublishEligibilityRequest
    | Unset = UNSET,
) -> BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse | None:
    """Batch get the eligibility status of multiple universes.

    Args:
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.
        body (BatchGetUniversePublishEligibilityRequest): Request to batch get universe publish
            eligibility for multiple users.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BatchGetUniversePublishEligibilityResponse | CoreContentApiErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
