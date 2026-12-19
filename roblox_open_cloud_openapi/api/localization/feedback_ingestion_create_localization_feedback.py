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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 20}}, 'x-roblox-scopes': [{'name': 'universe.localization:write', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Localization'}
"""


from ...models.create_localization_feedback_request import CreateLocalizationFeedbackRequest
from ...types import Unset


def _get_kwargs(
    *,
    body: CreateLocalizationFeedbackRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/feedback-api/v1/feedback/create-localization",
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 202:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateLocalizationFeedbackRequest | Unset = UNSET,
) -> Response[Any]:
    """Ingest a new localization feedback event.
    This endpoint is necessary cause RCC does not support protobuf, thus can't use default
    CreateFeedback ep.

    Args:
        body (CreateLocalizationFeedbackRequest | Unset): Request for M:FeedbackApi.Controllers.Fe
            edbackIngestionController.CreateLocalizationFeedback(FeedbackApi.Models.Requests.CreateLoc
            alizationFeedbackRequest,System.Threading.CancellationToken)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateLocalizationFeedbackRequest | Unset = UNSET,
) -> Response[Any]:
    """Ingest a new localization feedback event.
    This endpoint is necessary cause RCC does not support protobuf, thus can't use default
    CreateFeedback ep.

    Args:
        body (CreateLocalizationFeedbackRequest | Unset): Request for M:FeedbackApi.Controllers.Fe
            edbackIngestionController.CreateLocalizationFeedback(FeedbackApi.Models.Requests.CreateLoc
            alizationFeedbackRequest,System.Threading.CancellationToken)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
