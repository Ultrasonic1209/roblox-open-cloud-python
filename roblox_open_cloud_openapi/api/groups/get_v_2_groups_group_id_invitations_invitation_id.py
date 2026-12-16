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
from ...types import Response

"""
{'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 120}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 120}}, 'x-roblox-scopes': [{'name': 'group:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.group_invitation import GroupInvitation
from ...models.organizations_service_api_error_response import OrganizationsServiceApiErrorResponse


def _get_kwargs(
    group_id: int,
    invitation_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://groups.roblox.com/v2/groups/{group_id}/invitations/{invitation_id}".format(
            group_id=quote(str(group_id), safe=""),
            invitation_id=quote(str(invitation_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GroupInvitation | OrganizationsServiceApiErrorResponse | None:
    if response.status_code == 200:
        response_200 = GroupInvitation.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = OrganizationsServiceApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = OrganizationsServiceApiErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = OrganizationsServiceApiErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = OrganizationsServiceApiErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GroupInvitation | OrganizationsServiceApiErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    invitation_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[GroupInvitation | OrganizationsServiceApiErrorResponse]:
    """Get an invitation to a group

    Args:
        group_id (int):
        invitation_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GroupInvitation | OrganizationsServiceApiErrorResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        invitation_id=invitation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    invitation_id: int,
    *,
    client: AuthenticatedClient,
) -> GroupInvitation | OrganizationsServiceApiErrorResponse | None:
    """Get an invitation to a group

    Args:
        group_id (int):
        invitation_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GroupInvitation | OrganizationsServiceApiErrorResponse
    """

    return sync_detailed(
        group_id=group_id,
        invitation_id=invitation_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    invitation_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[GroupInvitation | OrganizationsServiceApiErrorResponse]:
    """Get an invitation to a group

    Args:
        group_id (int):
        invitation_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GroupInvitation | OrganizationsServiceApiErrorResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        invitation_id=invitation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    invitation_id: int,
    *,
    client: AuthenticatedClient,
) -> GroupInvitation | OrganizationsServiceApiErrorResponse | None:
    """Get an invitation to a group

    Args:
        group_id (int):
        invitation_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GroupInvitation | OrganizationsServiceApiErrorResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            invitation_id=invitation_id,
            client=client,
        )
    ).parsed
