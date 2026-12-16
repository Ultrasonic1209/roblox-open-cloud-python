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
{'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 50}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 50}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe.analytics.dashboard:write', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Analytics'}
"""


from ...models.custom_dashboards_update_dashboard_metadata_json_body import (
    CustomDashboardsUpdateDashboardMetadataJsonBody,
)
from ...models.open_cloud_error_response_of_custom_dashboard_error import OpenCloudErrorResponseOfCustomDashboardError
from ...models.update_dashboard_metadata_response import UpdateDashboardMetadataResponse
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    dashboard_id: str,
    *,
    body: CustomDashboardsUpdateDashboardMetadataJsonBody | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/analytics-custom-dashboards/v1/universes/{universe_id}/custom-dashboards/{dashboard_id}/metadata".format(
            universe_id=quote(str(universe_id), safe=""),
            dashboard_id=quote(str(dashboard_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse | None:
    if response.status_code == 200:
        response_200 = UpdateDashboardMetadataResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = OpenCloudErrorResponseOfCustomDashboardError.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = OpenCloudErrorResponseOfCustomDashboardError.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = OpenCloudErrorResponseOfCustomDashboardError.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = OpenCloudErrorResponseOfCustomDashboardError.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = OpenCloudErrorResponseOfCustomDashboardError.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = OpenCloudErrorResponseOfCustomDashboardError.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = OpenCloudErrorResponseOfCustomDashboardError.from_dict(response.json())

        return response_500

    if response.status_code == 503:
        response_503 = OpenCloudErrorResponseOfCustomDashboardError.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    dashboard_id: str,
    *,
    client: AuthenticatedClient,
    body: CustomDashboardsUpdateDashboardMetadataJsonBody | Unset = UNSET,
) -> Response[OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse]:
    """Updates dashboard metadata.

    Args:
        universe_id (int):
        dashboard_id (str):
        body (CustomDashboardsUpdateDashboardMetadataJsonBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        dashboard_id=dashboard_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    dashboard_id: str,
    *,
    client: AuthenticatedClient,
    body: CustomDashboardsUpdateDashboardMetadataJsonBody | Unset = UNSET,
) -> OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse | None:
    """Updates dashboard metadata.

    Args:
        universe_id (int):
        dashboard_id (str):
        body (CustomDashboardsUpdateDashboardMetadataJsonBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        dashboard_id=dashboard_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    dashboard_id: str,
    *,
    client: AuthenticatedClient,
    body: CustomDashboardsUpdateDashboardMetadataJsonBody | Unset = UNSET,
) -> Response[OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse]:
    """Updates dashboard metadata.

    Args:
        universe_id (int):
        dashboard_id (str):
        body (CustomDashboardsUpdateDashboardMetadataJsonBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        dashboard_id=dashboard_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    dashboard_id: str,
    *,
    client: AuthenticatedClient,
    body: CustomDashboardsUpdateDashboardMetadataJsonBody | Unset = UNSET,
) -> OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse | None:
    """Updates dashboard metadata.

    Args:
        universe_id (int):
        dashboard_id (str):
        body (CustomDashboardsUpdateDashboardMetadataJsonBody | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenCloudErrorResponseOfCustomDashboardError | UpdateDashboardMetadataResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            dashboard_id=dashboard_id,
            client=client,
            body=body,
        )
    ).parsed
