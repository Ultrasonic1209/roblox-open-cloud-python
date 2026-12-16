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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'feedback:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Interactions'}
"""


from ...models.experience_review_list_response import ExperienceReviewListResponse
from ...models.player_generated_reviews_service_error_response import PlayerGeneratedReviewsServiceErrorResponse
from ...models.review_category_type import ReviewCategoryType
from ...types import Unset


def _get_kwargs(
    asset_id: int,
    *,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    start_time: str | Unset = UNSET,
    end_time: str | Unset = UNSET,
    category_type: ReviewCategoryType | Unset = ReviewCategoryType.UNDEFINED,
    has_comment: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["cursor"] = cursor

    params["startTime"] = start_time

    params["endTime"] = end_time

    json_category_type: str | Unset = UNSET
    if not isinstance(category_type, Unset):
        json_category_type = category_type.value

    params["categoryType"] = json_category_type

    params["hasComment"] = has_comment

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{asset_id}/reviews".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse | None:
    if response.status_code == 200:
        response_200 = ExperienceReviewListResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PlayerGeneratedReviewsServiceErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = PlayerGeneratedReviewsServiceErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = PlayerGeneratedReviewsServiceErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse]:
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
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    start_time: str | Unset = UNSET,
    end_time: str | Unset = UNSET,
    category_type: ReviewCategoryType | Unset = ReviewCategoryType.UNDEFINED,
    has_comment: bool | Unset = False,
) -> Response[Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse]:
    """Returns reviews for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage
    channel.

    Args:
        asset_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        category_type (ReviewCategoryType | Unset):  Default: ReviewCategoryType.UNDEFINED.
        has_comment (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        limit=limit,
        cursor=cursor,
        start_time=start_time,
        end_time=end_time,
        category_type=category_type,
        has_comment=has_comment,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset_id: int,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    start_time: str | Unset = UNSET,
    end_time: str | Unset = UNSET,
    category_type: ReviewCategoryType | Unset = ReviewCategoryType.UNDEFINED,
    has_comment: bool | Unset = False,
) -> Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse | None:
    """Returns reviews for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage
    channel.

    Args:
        asset_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        category_type (ReviewCategoryType | Unset):  Default: ReviewCategoryType.UNDEFINED.
        has_comment (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse
    """

    return sync_detailed(
        asset_id=asset_id,
        client=client,
        limit=limit,
        cursor=cursor,
        start_time=start_time,
        end_time=end_time,
        category_type=category_type,
        has_comment=has_comment,
    ).parsed


async def asyncio_detailed(
    asset_id: int,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    start_time: str | Unset = UNSET,
    end_time: str | Unset = UNSET,
    category_type: ReviewCategoryType | Unset = ReviewCategoryType.UNDEFINED,
    has_comment: bool | Unset = False,
) -> Response[Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse]:
    """Returns reviews for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage
    channel.

    Args:
        asset_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        category_type (ReviewCategoryType | Unset):  Default: ReviewCategoryType.UNDEFINED.
        has_comment (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        limit=limit,
        cursor=cursor,
        start_time=start_time,
        end_time=end_time,
        category_type=category_type,
        has_comment=has_comment,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset_id: int,
    *,
    client: AuthenticatedClient,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    start_time: str | Unset = UNSET,
    end_time: str | Unset = UNSET,
    category_type: ReviewCategoryType | Unset = ReviewCategoryType.UNDEFINED,
    has_comment: bool | Unset = False,
) -> Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse | None:
    """Returns reviews for PlayerGeneratedReviewsService.Models.Channels.Types.ExperienceDiscoveryPage
    channel.

    Args:
        asset_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        category_type (ReviewCategoryType | Unset):  Default: ReviewCategoryType.UNDEFINED.
        has_comment (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ExperienceReviewListResponse | PlayerGeneratedReviewsServiceErrorResponse
    """

    return (
        await asyncio_detailed(
            asset_id=asset_id,
            client=client,
            limit=limit,
            cursor=cursor,
            start_time=start_time,
            end_time=end_time,
            category_type=category_type,
            has_comment=has_comment,
        )
    ).parsed
