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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 400}}, 'x-roblox-scopes': [{'name': 'group.announcement:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.get_v1_groups_group_id_announcements_limit import GetV1GroupsGroupIdAnnouncementsLimit
from ...models.get_v1_groups_group_id_announcements_sort_order import GetV1GroupsGroupIdAnnouncementsSortOrder
from ...models.roblox_web_web_api_models_api_page_response_roblox_groups_api_announcement_response_model import (
    RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel,
)
from ...types import Unset


def _get_kwargs(
    group_id: int,
    *,
    announcement_ids: list[str],
    content_format: str | Unset = UNSET,
    limit: GetV1GroupsGroupIdAnnouncementsLimit | Unset = GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdAnnouncementsSortOrder | Unset = GetV1GroupsGroupIdAnnouncementsSortOrder.ASC,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_announcement_ids = announcement_ids

    params["announcementIds"] = json_announcement_ids

    params["contentFormat"] = content_format

    json_limit: int | Unset = UNSET
    if not isinstance(limit, Unset):
        json_limit = limit.value

    params["limit"] = json_limit

    params["cursor"] = cursor

    json_sort_order: str | Unset = UNSET
    if not isinstance(sort_order, Unset):
        json_sort_order = sort_order.value

    params["sortOrder"] = json_sort_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/announcements".format(
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel | None:
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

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
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    announcement_ids: list[str],
    content_format: str | Unset = UNSET,
    limit: GetV1GroupsGroupIdAnnouncementsLimit | Unset = GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdAnnouncementsSortOrder | Unset = GetV1GroupsGroupIdAnnouncementsSortOrder.ASC,
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel]:
    """Lists the published announcements of a group, newest first, one page at a time. The page
    size can be 10 or 25. Other page sizes return 400. The sortOrder parameter has no effect. To
    get specific announcements, pass up to 25 IDs in announcementIds. The response is then one
    page with only those announcements. IDs that do not exist, belong to another group, or are
    drafts are left out. The caller must have permission to view the group's announcements. A
    caller who is not signed in has the guest role of the group. If announcement history is not
    available for the group, the list is empty, but lookup by announcementIds still works.
    Returns 405 when announcements are not available for the group.

    Args:
        group_id (int):
        announcement_ids (list[str]):
        content_format (str | Unset):
        limit (GetV1GroupsGroupIdAnnouncementsLimit | Unset):  Default:
            GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdAnnouncementsSortOrder | Unset):  Default:
            GetV1GroupsGroupIdAnnouncementsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        announcement_ids=announcement_ids,
        content_format=content_format,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    *,
    client: AuthenticatedClient,
    announcement_ids: list[str],
    content_format: str | Unset = UNSET,
    limit: GetV1GroupsGroupIdAnnouncementsLimit | Unset = GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdAnnouncementsSortOrder | Unset = GetV1GroupsGroupIdAnnouncementsSortOrder.ASC,
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel | None:
    """Lists the published announcements of a group, newest first, one page at a time. The page
    size can be 10 or 25. Other page sizes return 400. The sortOrder parameter has no effect. To
    get specific announcements, pass up to 25 IDs in announcementIds. The response is then one
    page with only those announcements. IDs that do not exist, belong to another group, or are
    drafts are left out. The caller must have permission to view the group's announcements. A
    caller who is not signed in has the guest role of the group. If announcement history is not
    available for the group, the list is empty, but lookup by announcementIds still works.
    Returns 405 when announcements are not available for the group.

    Args:
        group_id (int):
        announcement_ids (list[str]):
        content_format (str | Unset):
        limit (GetV1GroupsGroupIdAnnouncementsLimit | Unset):  Default:
            GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdAnnouncementsSortOrder | Unset):  Default:
            GetV1GroupsGroupIdAnnouncementsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        announcement_ids=announcement_ids,
        content_format=content_format,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    announcement_ids: list[str],
    content_format: str | Unset = UNSET,
    limit: GetV1GroupsGroupIdAnnouncementsLimit | Unset = GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdAnnouncementsSortOrder | Unset = GetV1GroupsGroupIdAnnouncementsSortOrder.ASC,
) -> Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel]:
    """Lists the published announcements of a group, newest first, one page at a time. The page
    size can be 10 or 25. Other page sizes return 400. The sortOrder parameter has no effect. To
    get specific announcements, pass up to 25 IDs in announcementIds. The response is then one
    page with only those announcements. IDs that do not exist, belong to another group, or are
    drafts are left out. The caller must have permission to view the group's announcements. A
    caller who is not signed in has the guest role of the group. If announcement history is not
    available for the group, the list is empty, but lookup by announcementIds still works.
    Returns 405 when announcements are not available for the group.

    Args:
        group_id (int):
        announcement_ids (list[str]):
        content_format (str | Unset):
        limit (GetV1GroupsGroupIdAnnouncementsLimit | Unset):  Default:
            GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdAnnouncementsSortOrder | Unset):  Default:
            GetV1GroupsGroupIdAnnouncementsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        announcement_ids=announcement_ids,
        content_format=content_format,
        limit=limit,
        cursor=cursor,
        sort_order=sort_order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    announcement_ids: list[str],
    content_format: str | Unset = UNSET,
    limit: GetV1GroupsGroupIdAnnouncementsLimit | Unset = GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10,
    cursor: str | Unset = UNSET,
    sort_order: GetV1GroupsGroupIdAnnouncementsSortOrder | Unset = GetV1GroupsGroupIdAnnouncementsSortOrder.ASC,
) -> Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel | None:
    """Lists the published announcements of a group, newest first, one page at a time. The page
    size can be 10 or 25. Other page sizes return 400. The sortOrder parameter has no effect. To
    get specific announcements, pass up to 25 IDs in announcementIds. The response is then one
    page with only those announcements. IDs that do not exist, belong to another group, or are
    drafts are left out. The caller must have permission to view the group's announcements. A
    caller who is not signed in has the guest role of the group. If announcement history is not
    available for the group, the list is empty, but lookup by announcementIds still works.
    Returns 405 when announcements are not available for the group.

    Args:
        group_id (int):
        announcement_ids (list[str]):
        content_format (str | Unset):
        limit (GetV1GroupsGroupIdAnnouncementsLimit | Unset):  Default:
            GetV1GroupsGroupIdAnnouncementsLimit.VALUE_10.
        cursor (str | Unset):
        sort_order (GetV1GroupsGroupIdAnnouncementsSortOrder | Unset):  Default:
            GetV1GroupsGroupIdAnnouncementsSortOrder.ASC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIModelsApiPageResponseRobloxGroupsApiAnnouncementResponseModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            announcement_ids=announcement_ids,
            content_format=content_format,
            limit=limit,
            cursor=cursor,
            sort_order=sort_order,
        )
    ).parsed
