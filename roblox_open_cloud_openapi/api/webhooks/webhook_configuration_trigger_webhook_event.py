from http import HTTPStatus
from typing import TYPE_CHECKING, Any, cast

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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'webhook.sample-notification:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Webhooks'}
"""


from ...models.trigger_webhook_event_request import TriggerWebhookEventRequest
from ...models.webhook_configuration_gateway_error_response import WebhookConfigurationGatewayErrorResponse


def _get_kwargs(
    *,
    body: TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/webhook-configuration/v1/webhooks/event/trigger",
    }

    if isinstance(body, TriggerWebhookEventRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, TriggerWebhookEventRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, TriggerWebhookEventRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, TriggerWebhookEventRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | WebhookConfigurationGatewayErrorResponse | None:
    if response.status_code == 200:
        response_200 = cast(Any, None)
        return response_200

    if response.status_code == 400:
        response_400 = WebhookConfigurationGatewayErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = WebhookConfigurationGatewayErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 429:
        response_429 = WebhookConfigurationGatewayErrorResponse.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | WebhookConfigurationGatewayErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | Unset = UNSET,
) -> Response[Any | WebhookConfigurationGatewayErrorResponse]:
    """Trigger a sample webhook event

    Args:
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookConfigurationGatewayErrorResponse]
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
    body: TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | Unset = UNSET,
) -> Any | WebhookConfigurationGatewayErrorResponse | None:
    """Trigger a sample webhook event

    Args:
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookConfigurationGatewayErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | Unset = UNSET,
) -> Response[Any | WebhookConfigurationGatewayErrorResponse]:
    """Trigger a sample webhook event

    Args:
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | WebhookConfigurationGatewayErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | TriggerWebhookEventRequest
    | Unset = UNSET,
) -> Any | WebhookConfigurationGatewayErrorResponse | None:
    """Trigger a sample webhook event

    Args:
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.
        body (TriggerWebhookEventRequest): Request to trigger webhook event.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | WebhookConfigurationGatewayErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
