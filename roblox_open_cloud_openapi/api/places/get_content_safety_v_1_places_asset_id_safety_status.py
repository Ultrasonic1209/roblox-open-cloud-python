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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 500}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 500}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 500}, 'perIpOauth2Override': {'period': 'MINUTE', 'maxInPeriod': 500}}, 'x-roblox-scopes': [{'name': 'universe.place:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Places'}
"""


from ...models.error_result import ErrorResult
from ...models.gateway_error_body import GatewayErrorBody
from ...models.get_place_safety_status_by_id_response import GetPlaceSafetyStatusByIdResponse


def _get_kwargs(
    asset_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/content-safety/v1/places/{asset_id}/safety-status".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse | None:
    if response.status_code == 200:
        response_200 = GetPlaceSafetyStatusByIdResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResult.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = GatewayErrorBody.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResult.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResult.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = ErrorResult.from_dict(response.json())

        return response_500

    if response.status_code == 502:
        response_502 = GatewayErrorBody.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ErrorResult.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    asset_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse]:
    """Retrieves the safety status of a place. Requires edit permission on the
    place's universe.

    Args:
        asset_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: int,
    *,
    client: AuthenticatedClient,
) -> ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse | None:
    """Retrieves the safety status of a place. Requires edit permission on the
    place's universe.

    Args:
        asset_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    asset_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse]:
    """Retrieves the safety status of a place. Requires edit permission on the
    place's universe.

    Args:
        asset_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: int,
    *,
    client: AuthenticatedClient,
) -> ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse | None:
    """Retrieves the safety status of a place. Requires edit permission on the
    place's universe.

    Args:
        asset_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResult | GatewayErrorBody | GetPlaceSafetyStatusByIdResponse
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
        )
    ).parsed
