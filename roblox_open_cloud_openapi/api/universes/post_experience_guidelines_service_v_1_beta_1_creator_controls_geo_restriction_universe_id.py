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


from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 10}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe.audience-restriction:write', 'targetResourceSpecifier': 'creator-controls-geo-restriction', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.status import Status
from ...models.v1_beta_1_save_creator_controls_geo_restriction_request import (
    V1Beta1SaveCreatorControlsGeoRestrictionRequest,
)
from ...models.v1_beta_1_save_creator_controls_geo_restriction_response import (
    V1Beta1SaveCreatorControlsGeoRestrictionResponse,
)
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    body: V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/experience-guidelines-service/v1beta1/creator-controls-geo-restriction/{universe_id}".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse:
    if response.status_code == 200:
        response_200 = V1Beta1SaveCreatorControlsGeoRestrictionResponse.from_dict(response.json())

        return response_200

    response_default = Status.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset = UNSET,
) -> Response[Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse]:
    """Saves the creator controls geo restriction for an experience.

    Args:
        universe_id (int):
        body (V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset): The request to save the
            geo restriction for creator controls.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset = UNSET,
) -> Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse | None:
    """Saves the creator controls geo restriction for an experience.

    Args:
        universe_id (int):
        body (V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset): The request to save the
            geo restriction for creator controls.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset = UNSET,
) -> Response[Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse]:
    """Saves the creator controls geo restriction for an experience.

    Args:
        universe_id (int):
        body (V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset): The request to save the
            geo restriction for creator controls.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset = UNSET,
) -> Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse | None:
    """Saves the creator controls geo restriction for an experience.

    Args:
        universe_id (int):
        body (V1Beta1SaveCreatorControlsGeoRestrictionRequest | Unset): The request to save the
            geo restriction for creator controls.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Status | V1Beta1SaveCreatorControlsGeoRestrictionResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            body=body,
        )
    ).parsed
