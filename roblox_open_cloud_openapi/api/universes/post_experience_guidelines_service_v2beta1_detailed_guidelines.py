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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 10}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe.content-maturity:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.status import Status
from ...models.v2_beta_1_get_detailed_guidelines_request import V2Beta1GetDetailedGuidelinesRequest
from ...models.v2_beta_1_get_detailed_guidelines_response import V2Beta1GetDetailedGuidelinesResponse
from ...types import Unset


def _get_kwargs(
    *,
    body: V2Beta1GetDetailedGuidelinesRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/experience-guidelines-service/v2beta1/detailed-guidelines",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Status | V2Beta1GetDetailedGuidelinesResponse:
    if response.status_code == 200:
        response_200 = V2Beta1GetDetailedGuidelinesResponse.from_dict(response.json())

        return response_200

    response_default = Status.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Status | V2Beta1GetDetailedGuidelinesResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: V2Beta1GetDetailedGuidelinesRequest | Unset = UNSET,
) -> Response[Status | V2Beta1GetDetailedGuidelinesResponse]:
    """Gets the detailed age guidelines for an experience.

    Args:
        body (V2Beta1GetDetailedGuidelinesRequest | Unset): Get the detailed guidelines request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Status | V2Beta1GetDetailedGuidelinesResponse]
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
    body: V2Beta1GetDetailedGuidelinesRequest | Unset = UNSET,
) -> Status | V2Beta1GetDetailedGuidelinesResponse | None:
    """Gets the detailed age guidelines for an experience.

    Args:
        body (V2Beta1GetDetailedGuidelinesRequest | Unset): Get the detailed guidelines request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Status | V2Beta1GetDetailedGuidelinesResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: V2Beta1GetDetailedGuidelinesRequest | Unset = UNSET,
) -> Response[Status | V2Beta1GetDetailedGuidelinesResponse]:
    """Gets the detailed age guidelines for an experience.

    Args:
        body (V2Beta1GetDetailedGuidelinesRequest | Unset): Get the detailed guidelines request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Status | V2Beta1GetDetailedGuidelinesResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: V2Beta1GetDetailedGuidelinesRequest | Unset = UNSET,
) -> Status | V2Beta1GetDetailedGuidelinesResponse | None:
    """Gets the detailed age guidelines for an experience.

    Args:
        body (V2Beta1GetDetailedGuidelinesRequest | Unset): Get the detailed guidelines request.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Status | V2Beta1GetDetailedGuidelinesResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
