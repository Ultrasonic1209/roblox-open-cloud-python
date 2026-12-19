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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'webhook:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Webhooks'}
"""


from ...models.update_webhook_configuration_request import UpdateWebhookConfigurationRequest
from ...models.webhook_configuration_gateway_error_response import WebhookConfigurationGatewayErrorResponse
from ...models.webhook_configuration_response import WebhookConfigurationResponse


def _get_kwargs(
    webhook_configuration_id: str,
    *,
    body: UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/webhook-configuration/v1/webhooks/{webhook_configuration_id}".format(
            webhook_configuration_id=quote(str(webhook_configuration_id), safe=""),
        ),
    }

    if isinstance(body, UpdateWebhookConfigurationRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, UpdateWebhookConfigurationRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, UpdateWebhookConfigurationRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, UpdateWebhookConfigurationRequest):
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
    webhook_configuration_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | Unset = UNSET,
) -> Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]:
    """Update a webhook.

    Args:
        webhook_configuration_id (str):
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]
    """

    kwargs = _get_kwargs(
        webhook_configuration_id=webhook_configuration_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    webhook_configuration_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | Unset = UNSET,
) -> WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse | None:
    """Update a webhook.

    Args:
        webhook_configuration_id (str):
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse
    """

    return sync_detailed(
        webhook_configuration_id=webhook_configuration_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    webhook_configuration_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | Unset = UNSET,
) -> Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]:
    """Update a webhook.

    Args:
        webhook_configuration_id (str):
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse]
    """

    kwargs = _get_kwargs(
        webhook_configuration_id=webhook_configuration_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    webhook_configuration_id: str,
    *,
    client: AuthenticatedClient,
    body: UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | UpdateWebhookConfigurationRequest
    | Unset = UNSET,
) -> WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse | None:
    """Update a webhook.

    Args:
        webhook_configuration_id (str):
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.
        body (UpdateWebhookConfigurationRequest): Request for updating webhook configuration.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        WebhookConfigurationGatewayErrorResponse | WebhookConfigurationResponse
    """

    return (
        await asyncio_detailed(
            webhook_configuration_id=webhook_configuration_id,
            client=client,
            body=body,
        )
    ).parsed
