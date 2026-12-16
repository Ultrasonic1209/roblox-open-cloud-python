from http import HTTPStatus
from typing import TYPE_CHECKING, Any, cast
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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'feedback:write', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Interactions'}
"""


from ...models.comment_report_request import CommentReportRequest
from ...models.player_generated_reviews_service_error_response import PlayerGeneratedReviewsServiceErrorResponse
from ...types import Unset


def _get_kwargs(
    review_id: str,
    *,
    body: CommentReportRequest | CommentReportRequest | CommentReportRequest | CommentReportRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/player-generated-reviews-service/v1/channels/experience-discovery-page/reviews/{review_id}/report".format(
            review_id=quote(str(review_id), safe=""),
        ),
    }

    if isinstance(body, CommentReportRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CommentReportRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CommentReportRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CommentReportRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PlayerGeneratedReviewsServiceErrorResponse | None:
    if response.status_code == 201:
        response_201 = cast(Any, None)
        return response_201

    if response.status_code == 400:
        response_400 = PlayerGeneratedReviewsServiceErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PlayerGeneratedReviewsServiceErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = PlayerGeneratedReviewsServiceErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = PlayerGeneratedReviewsServiceErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PlayerGeneratedReviewsServiceErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    review_id: str,
    *,
    client: AuthenticatedClient,
    body: CommentReportRequest | CommentReportRequest | CommentReportRequest | CommentReportRequest | Unset = UNSET,
) -> Response[Any | PlayerGeneratedReviewsServiceErrorResponse]:
    """Creates new report for specified review for
    PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

    Args:
        review_id (str):
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlayerGeneratedReviewsServiceErrorResponse]
    """

    kwargs = _get_kwargs(
        review_id=review_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    review_id: str,
    *,
    client: AuthenticatedClient,
    body: CommentReportRequest | CommentReportRequest | CommentReportRequest | CommentReportRequest | Unset = UNSET,
) -> Any | PlayerGeneratedReviewsServiceErrorResponse | None:
    """Creates new report for specified review for
    PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

    Args:
        review_id (str):
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlayerGeneratedReviewsServiceErrorResponse
    """

    return sync_detailed(
        review_id=review_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    review_id: str,
    *,
    client: AuthenticatedClient,
    body: CommentReportRequest | CommentReportRequest | CommentReportRequest | CommentReportRequest | Unset = UNSET,
) -> Response[Any | PlayerGeneratedReviewsServiceErrorResponse]:
    """Creates new report for specified review for
    PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

    Args:
        review_id (str):
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PlayerGeneratedReviewsServiceErrorResponse]
    """

    kwargs = _get_kwargs(
        review_id=review_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    review_id: str,
    *,
    client: AuthenticatedClient,
    body: CommentReportRequest | CommentReportRequest | CommentReportRequest | CommentReportRequest | Unset = UNSET,
) -> Any | PlayerGeneratedReviewsServiceErrorResponse | None:
    """Creates new report for specified review for
    PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage channel.

    Args:
        review_id (str):
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports
        body (CommentReportRequest | Unset): Request model for reports

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PlayerGeneratedReviewsServiceErrorResponse
    """

    return (
        await asyncio_detailed(
            review_id=review_id,
            client=client,
            body=body,
        )
    ).parsed
