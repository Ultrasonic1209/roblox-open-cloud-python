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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 10}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 30}}, 'x-roblox-scopes': [{'name': 'group.announcement:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_groups_api_announcement_draft_response_model import RobloxGroupsApiAnnouncementDraftResponseModel
from ...models.roblox_groups_api_create_announcement_draft_request import RobloxGroupsApiCreateAnnouncementDraftRequest


def _get_kwargs(
    group_id: int,
    *,
    body: RobloxGroupsApiCreateAnnouncementDraftRequest | RobloxGroupsApiCreateAnnouncementDraftRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/announcements/drafts".format(
            group_id=quote(str(group_id), safe=""),
        ),
    }

    if isinstance(body, RobloxGroupsApiCreateAnnouncementDraftRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxGroupsApiCreateAnnouncementDraftRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiAnnouncementDraftResponseModel | None:
    if response.status_code == 200:
        response_200 = RobloxGroupsApiAnnouncementDraftResponseModel.from_dict(response.json())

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
) -> Response[Any | RobloxGroupsApiAnnouncementDraftResponseModel]:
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
    body: RobloxGroupsApiCreateAnnouncementDraftRequest | RobloxGroupsApiCreateAnnouncementDraftRequest | Unset = UNSET,
) -> Response[Any | RobloxGroupsApiAnnouncementDraftResponseModel]:
    """Create Group Announcement Draft

     Creates a draft. You need permission to post announcements. Publish
    the draft to make it visible.

    - You can have one unpublished draft per group and a limited number
      across groups. You can't delete drafts. Edit and publish your
      existing draft before creating another.
    - The text filter checks the title and body.
    - To include an image, follow the Assets API
      [guide](https://create.roblox.com/docs/cloud/guides/usage-assets)
      to upload an Image asset you created.
      Other images currently return `500`. Wait for moderation to
      approve the image before publishing.

    If announcements are unavailable for the group, the request returns
    `405`.

    Args:
        group_id (int):
        body (RobloxGroupsApiCreateAnnouncementDraftRequest): A request model for creating an
            announcement draft.
        body (RobloxGroupsApiCreateAnnouncementDraftRequest): A request model for creating an
            announcement draft.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiAnnouncementDraftResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiCreateAnnouncementDraftRequest | RobloxGroupsApiCreateAnnouncementDraftRequest | Unset = UNSET,
) -> Any | RobloxGroupsApiAnnouncementDraftResponseModel | None:
    """Create Group Announcement Draft

     Creates a draft. You need permission to post announcements. Publish
    the draft to make it visible.

    - You can have one unpublished draft per group and a limited number
      across groups. You can't delete drafts. Edit and publish your
      existing draft before creating another.
    - The text filter checks the title and body.
    - To include an image, follow the Assets API
      [guide](https://create.roblox.com/docs/cloud/guides/usage-assets)
      to upload an Image asset you created.
      Other images currently return `500`. Wait for moderation to
      approve the image before publishing.

    If announcements are unavailable for the group, the request returns
    `405`.

    Args:
        group_id (int):
        body (RobloxGroupsApiCreateAnnouncementDraftRequest): A request model for creating an
            announcement draft.
        body (RobloxGroupsApiCreateAnnouncementDraftRequest): A request model for creating an
            announcement draft.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiAnnouncementDraftResponseModel
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiCreateAnnouncementDraftRequest | RobloxGroupsApiCreateAnnouncementDraftRequest | Unset = UNSET,
) -> Response[Any | RobloxGroupsApiAnnouncementDraftResponseModel]:
    """Create Group Announcement Draft

     Creates a draft. You need permission to post announcements. Publish
    the draft to make it visible.

    - You can have one unpublished draft per group and a limited number
      across groups. You can't delete drafts. Edit and publish your
      existing draft before creating another.
    - The text filter checks the title and body.
    - To include an image, follow the Assets API
      [guide](https://create.roblox.com/docs/cloud/guides/usage-assets)
      to upload an Image asset you created.
      Other images currently return `500`. Wait for moderation to
      approve the image before publishing.

    If announcements are unavailable for the group, the request returns
    `405`.

    Args:
        group_id (int):
        body (RobloxGroupsApiCreateAnnouncementDraftRequest): A request model for creating an
            announcement draft.
        body (RobloxGroupsApiCreateAnnouncementDraftRequest): A request model for creating an
            announcement draft.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiAnnouncementDraftResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiCreateAnnouncementDraftRequest | RobloxGroupsApiCreateAnnouncementDraftRequest | Unset = UNSET,
) -> Any | RobloxGroupsApiAnnouncementDraftResponseModel | None:
    """Create Group Announcement Draft

     Creates a draft. You need permission to post announcements. Publish
    the draft to make it visible.

    - You can have one unpublished draft per group and a limited number
      across groups. You can't delete drafts. Edit and publish your
      existing draft before creating another.
    - The text filter checks the title and body.
    - To include an image, follow the Assets API
      [guide](https://create.roblox.com/docs/cloud/guides/usage-assets)
      to upload an Image asset you created.
      Other images currently return `500`. Wait for moderation to
      approve the image before publishing.

    If announcements are unavailable for the group, the request returns
    `405`.

    Args:
        group_id (int):
        body (RobloxGroupsApiCreateAnnouncementDraftRequest): A request model for creating an
            announcement draft.
        body (RobloxGroupsApiCreateAnnouncementDraftRequest): A request model for creating an
            announcement draft.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiAnnouncementDraftResponseModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            body=body,
        )
    ).parsed
