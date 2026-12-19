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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}}, 'x-roblox-scopes': [{'name': 'webhook:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Webhooks'}
"""


from ...models.create_webhook_configuration_request import CreateWebhookConfigurationRequest
from ...models.webhook_configuration_gateway_error_response import WebhookConfigurationGatewayErrorResponse
from ...models.webhook_configuration_response import WebhookConfigurationResponse


def _get_kwargs(
    universe_id: int,
    *,
    body: CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhook-configuration/v1/universes/{universe_id}/webhooks".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    if isinstance(body, CreateWebhookConfigurationRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CreateWebhookConfigurationRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateWebhookConfigurationRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CreateWebhookConfigurationRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse | None:
    if response.status_code == 200:
        response_200 = WebhookConfigurationResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = WebhookConfigurationGatewayErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = WebhookConfigurationGatewayErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = WebhookConfigurationGatewayErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = WebhookConfigurationGatewayErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 429:
        response_429 = WebhookConfigurationGatewayErrorResponse.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]:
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
    body: CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | Unset = UNSET,
) -> Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]:
    """Creates a webhook configuration for a universe (experience).

    Args:
        universe_id (int):
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]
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
    body: CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | Unset = UNSET,
) -> WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse | None:
    """Creates a webhook configuration for a universe (experience).

    Args:
        universe_id (int):
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse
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
    body: CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | Unset = UNSET,
) -> Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]:
    """Creates a webhook configuration for a universe (experience).

    Args:
        universe_id (int):
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]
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
    body: CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | CreateWebhookConfigurationRequest
    | Unset = UNSET,
) -> WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse | None:
    """Creates a webhook configuration for a universe (experience).

    Args:
        universe_id (int):
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.
        body (CreateWebhookConfigurationRequest): Request for creating webhook configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            body=body,
        )
    ).parsed
