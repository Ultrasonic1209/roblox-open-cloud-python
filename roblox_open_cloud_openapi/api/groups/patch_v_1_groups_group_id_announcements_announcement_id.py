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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'group.announcement:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_groups_api_update_announcement_request import RobloxGroupsApiUpdateAnnouncementRequest
from ...models.roblox_groups_api_update_announcement_response_model import (
    RobloxGroupsApiUpdateAnnouncementResponseModel,
)


def _get_kwargs(
    group_id: int,
    announcement_id: str,
    *,
    body: RobloxGroupsApiUpdateAnnouncementRequest | RobloxGroupsApiUpdateAnnouncementRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/announcements/{announcement_id}".format(
            group_id=quote(str(group_id), safe=""),
            announcement_id=quote(str(announcement_id), safe=""),
        ),
    }

    if isinstance(body, RobloxGroupsApiUpdateAnnouncementRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxGroupsApiUpdateAnnouncementRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiUpdateAnnouncementResponseModel | None:
    if response.status_code == 200:
        response_200 = RobloxGroupsApiUpdateAnnouncementResponseModel.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 405:
        response_405 = cast(Any, None)
        return response_405

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGroupsApiUpdateAnnouncementResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    announcement_id: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiUpdateAnnouncementRequest | RobloxGroupsApiUpdateAnnouncementRequest | Unset = UNSET,
) -> Response[Any | RobloxGroupsApiUpdateAnnouncementResponseModel]:
    """Edits an announcement or a draft that the caller wrote. Only the author can edit. Other
    callers get 403, and so does an ID from another group. The caller must still be able to post
    announcements in the group. Fields that are not set do not change. An ID that does not exist
    returns 400. The title of a published announcement cannot change. The text filter checks new
    text again. A new image must be an Image asset that the caller created. Any other image fails
    the request with 500. This is a known issue. While moderation reviews a new image, readers
    still see the old image. Returns 405 when announcements are not available for the group.

    Args:
        group_id (int):
        announcement_id (str):
        body (RobloxGroupsApiUpdateAnnouncementRequest): A request model for updating an
            announcement (draft or published).
        body (RobloxGroupsApiUpdateAnnouncementRequest): A request model for updating an
            announcement (draft or published).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiUpdateAnnouncementResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        announcement_id=announcement_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    announcement_id: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiUpdateAnnouncementRequest | RobloxGroupsApiUpdateAnnouncementRequest | Unset = UNSET,
) -> Any | RobloxGroupsApiUpdateAnnouncementResponseModel | None:
    """Edits an announcement or a draft that the caller wrote. Only the author can edit. Other
    callers get 403, and so does an ID from another group. The caller must still be able to post
    announcements in the group. Fields that are not set do not change. An ID that does not exist
    returns 400. The title of a published announcement cannot change. The text filter checks new
    text again. A new image must be an Image asset that the caller created. Any other image fails
    the request with 500. This is a known issue. While moderation reviews a new image, readers
    still see the old image. Returns 405 when announcements are not available for the group.

    Args:
        group_id (int):
        announcement_id (str):
        body (RobloxGroupsApiUpdateAnnouncementRequest): A request model for updating an
            announcement (draft or published).
        body (RobloxGroupsApiUpdateAnnouncementRequest): A request model for updating an
            announcement (draft or published).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiUpdateAnnouncementResponseModel
    """

    return sync_detailed(
        group_id=group_id,
        announcement_id=announcement_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    announcement_id: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiUpdateAnnouncementRequest | RobloxGroupsApiUpdateAnnouncementRequest | Unset = UNSET,
) -> Response[Any | RobloxGroupsApiUpdateAnnouncementResponseModel]:
    """Edits an announcement or a draft that the caller wrote. Only the author can edit. Other
    callers get 403, and so does an ID from another group. The caller must still be able to post
    announcements in the group. Fields that are not set do not change. An ID that does not exist
    returns 400. The title of a published announcement cannot change. The text filter checks new
    text again. A new image must be an Image asset that the caller created. Any other image fails
    the request with 500. This is a known issue. While moderation reviews a new image, readers
    still see the old image. Returns 405 when announcements are not available for the group.

    Args:
        group_id (int):
        announcement_id (str):
        body (RobloxGroupsApiUpdateAnnouncementRequest): A request model for updating an
            announcement (draft or published).
        body (RobloxGroupsApiUpdateAnnouncementRequest): A request model for updating an
            announcement (draft or published).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiUpdateAnnouncementResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        announcement_id=announcement_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    announcement_id: str,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiUpdateAnnouncementRequest | RobloxGroupsApiUpdateAnnouncementRequest | Unset = UNSET,
) -> Any | RobloxGroupsApiUpdateAnnouncementResponseModel | None:
    """Edits an announcement or a draft that the caller wrote. Only the author can edit. Other
    callers get 403, and so does an ID from another group. The caller must still be able to post
    announcements in the group. Fields that are not set do not change. An ID that does not exist
    returns 400. The title of a published announcement cannot change. The text filter checks new
    text again. A new image must be an Image asset that the caller created. Any other image fails
    the request with 500. This is a known issue. While moderation reviews a new image, readers
    still see the old image. Returns 405 when announcements are not available for the group.

    Args:
        group_id (int):
        announcement_id (str):
        body (RobloxGroupsApiUpdateAnnouncementRequest): A request model for updating an
            announcement (draft or published).
        body (RobloxGroupsApiUpdateAnnouncementRequest): A request model for updating an
            announcement (draft or published).

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiUpdateAnnouncementResponseModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            announcement_id=announcement_id,
            client=client,
            body=body,
        )
    ).parsed
