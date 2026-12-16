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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 10}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'feedback:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Interactions'}
"""


from io import BytesIO

from ...models.review_category_type import ReviewCategoryType
from ...types import File, Unset


def _get_kwargs(
    asset_id: int,
    *,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
    start_time: str | Unset = UNSET,
    end_time: str | Unset = UNSET,
    category_type: ReviewCategoryType | Unset = ReviewCategoryType.UNDEFINED,
    has_comment: bool | Unset = False,
    device_type: list[str] | Unset = UNSET,
    operating_system_type: list[str] | Unset = UNSET,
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

    json_device_type: list[str] | Unset = UNSET
    if not isinstance(device_type, Unset):
        json_device_type = device_type

    params["deviceType"] = json_device_type

    json_operating_system_type: list[str] | Unset = UNSET
    if not isinstance(operating_system_type, Unset):
        json_operating_system_type = operating_system_type

    params["operatingSystemType"] = json_operating_system_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/player-generated-reviews-service/v1/channels/experience-discovery-page/assets/{asset_id}/reviews/export".format(
            asset_id=quote(str(asset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> File | None:
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.text))

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[File]:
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
    device_type: list[str] | Unset = UNSET,
    operating_system_type: list[str] | Unset = UNSET,
) -> Response[File]:
    """Returns a csv file player to creator feedback.

    Args:
        asset_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        category_type (ReviewCategoryType | Unset):  Default: ReviewCategoryType.UNDEFINED.
        has_comment (bool | Unset):  Default: False.
        device_type (list[str] | Unset):
        operating_system_type (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        limit=limit,
        cursor=cursor,
        start_time=start_time,
        end_time=end_time,
        category_type=category_type,
        has_comment=has_comment,
        device_type=device_type,
        operating_system_type=operating_system_type,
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
    device_type: list[str] | Unset = UNSET,
    operating_system_type: list[str] | Unset = UNSET,
) -> File | None:
    """Returns a csv file player to creator feedback.

    Args:
        asset_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        category_type (ReviewCategoryType | Unset):  Default: ReviewCategoryType.UNDEFINED.
        has_comment (bool | Unset):  Default: False.
        device_type (list[str] | Unset):
        operating_system_type (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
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
        device_type=device_type,
        operating_system_type=operating_system_type,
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
    device_type: list[str] | Unset = UNSET,
    operating_system_type: list[str] | Unset = UNSET,
) -> Response[File]:
    """Returns a csv file player to creator feedback.

    Args:
        asset_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        category_type (ReviewCategoryType | Unset):  Default: ReviewCategoryType.UNDEFINED.
        has_comment (bool | Unset):  Default: False.
        device_type (list[str] | Unset):
        operating_system_type (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        limit=limit,
        cursor=cursor,
        start_time=start_time,
        end_time=end_time,
        category_type=category_type,
        has_comment=has_comment,
        device_type=device_type,
        operating_system_type=operating_system_type,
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
    device_type: list[str] | Unset = UNSET,
    operating_system_type: list[str] | Unset = UNSET,
) -> File | None:
    """Returns a csv file player to creator feedback.

    Args:
        asset_id (int):
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        category_type (ReviewCategoryType | Unset):  Default: ReviewCategoryType.UNDEFINED.
        has_comment (bool | Unset):  Default: False.
        device_type (list[str] | Unset):
        operating_system_type (list[str] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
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
            device_type=device_type,
            operating_system_type=operating_system_type,
        )
    ).parsed
