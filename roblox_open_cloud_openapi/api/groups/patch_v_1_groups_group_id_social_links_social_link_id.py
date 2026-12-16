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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'group.social-link:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_groups_api_social_link_request import RobloxGroupsApiSocialLinkRequest
from ...models.roblox_web_web_api_api_empty_response_model import RobloxWebWebAPIApiEmptyResponseModel


def _get_kwargs(
    group_id: int,
    social_link_id: int,
    *,
    body: RobloxGroupsApiSocialLinkRequest | RobloxGroupsApiSocialLinkRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/social-links/{social_link_id}".format(
            group_id=quote(str(group_id), safe=""),
            social_link_id=quote(str(social_link_id), safe=""),
        ),
    }

    if isinstance(body, RobloxGroupsApiSocialLinkRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxGroupsApiSocialLinkRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    if response.status_code == 200:
        response_200 = RobloxWebWebAPIApiEmptyResponseModel.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    social_link_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiSocialLinkRequest | RobloxGroupsApiSocialLinkRequest | Unset = UNSET,
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    """Updates a social link on a group. The request replaces the type, URL, and title of the link. The
    caller must own the group or have permission to configure the social links of the group. Callers who
    are not eligible to create social links get an error. The social link must belong to the group. The
    text filter checks the title. A moderated title gets an error. A group can have only one social link
    of each type.

    Args:
        group_id (int):
        social_link_id (int):
        body (RobloxGroupsApiSocialLinkRequest): The type, URL, and title of a social link.
        body (RobloxGroupsApiSocialLinkRequest): The type, URL, and title of a social link.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIApiEmptyResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        social_link_id=social_link_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    social_link_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiSocialLinkRequest | RobloxGroupsApiSocialLinkRequest | Unset = UNSET,
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    """Updates a social link on a group. The request replaces the type, URL, and title of the link. The
    caller must own the group or have permission to configure the social links of the group. Callers who
    are not eligible to create social links get an error. The social link must belong to the group. The
    text filter checks the title. A moderated title gets an error. A group can have only one social link
    of each type.

    Args:
        group_id (int):
        social_link_id (int):
        body (RobloxGroupsApiSocialLinkRequest): The type, URL, and title of a social link.
        body (RobloxGroupsApiSocialLinkRequest): The type, URL, and title of a social link.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIApiEmptyResponseModel
    """

    return sync_detailed(
        group_id=group_id,
        social_link_id=social_link_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    social_link_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiSocialLinkRequest | RobloxGroupsApiSocialLinkRequest | Unset = UNSET,
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    """Updates a social link on a group. The request replaces the type, URL, and title of the link. The
    caller must own the group or have permission to configure the social links of the group. Callers who
    are not eligible to create social links get an error. The social link must belong to the group. The
    text filter checks the title. A moderated title gets an error. A group can have only one social link
    of each type.

    Args:
        group_id (int):
        social_link_id (int):
        body (RobloxGroupsApiSocialLinkRequest): The type, URL, and title of a social link.
        body (RobloxGroupsApiSocialLinkRequest): The type, URL, and title of a social link.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIApiEmptyResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        social_link_id=social_link_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    social_link_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxGroupsApiSocialLinkRequest | RobloxGroupsApiSocialLinkRequest | Unset = UNSET,
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    """Updates a social link on a group. The request replaces the type, URL, and title of the link. The
    caller must own the group or have permission to configure the social links of the group. Callers who
    are not eligible to create social links get an error. The social link must belong to the group. The
    text filter checks the title. A moderated title gets an error. A group can have only one social link
    of each type.

    Args:
        group_id (int):
        social_link_id (int):
        body (RobloxGroupsApiSocialLinkRequest): The type, URL, and title of a social link.
        body (RobloxGroupsApiSocialLinkRequest): The type, URL, and title of a social link.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIApiEmptyResponseModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            social_link_id=social_link_id,
            client=client,
            body=body,
        )
    ).parsed
