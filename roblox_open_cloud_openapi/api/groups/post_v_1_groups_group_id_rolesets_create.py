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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'group.role:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_groups_api_group_role_response import RobloxGroupsApiGroupRoleResponse
from ...models.roblox_groups_api_models_request_create_role_set_request import (
    RobloxGroupsApiModelsRequestCreateRoleSetRequest,
)


def _get_kwargs(
    group_id: int,
    *,
    body: RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/rolesets/create".format(
            group_id=quote(str(group_id), safe=""),
        ),
    }

    if isinstance(body, RobloxGroupsApiModelsRequestCreateRoleSetRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxGroupsApiModelsRequestCreateRoleSetRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxGroupsApiGroupRoleResponse | None:
    if response.status_code == 200:
        response_200 = RobloxGroupsApiGroupRoleResponse.from_dict(response.json())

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

    if response.status_code == 412:
        response_412 = cast(Any, None)
        return response_412

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxGroupsApiGroupRoleResponse]:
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
    body: RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | Unset = UNSET,
) -> Response[Any | RobloxGroupsApiGroupRoleResponse]:
    """Create Group Role

     Creates a role for free. You must own the group or have permission
    to create roles.

    - The new role appears directly above the base Member role, or above
      the auto-assigned role in older groups that have one.
    - Set `rank` from 1 to 255. Some older groups reserve 255 for the
      owner role.
    - The role name must be unique in the group. The text filter checks
      the name and description.

    The request fails if the group is locked, has reached its role
    limit, or another role is being created or moved in the group.

    Args:
        group_id (int):
        body (RobloxGroupsApiModelsRequestCreateRoleSetRequest): A role to create.
        body (RobloxGroupsApiModelsRequestCreateRoleSetRequest): A role to create.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiGroupRoleResponse]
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
    body: RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | Unset = UNSET,
) -> Any | RobloxGroupsApiGroupRoleResponse | None:
    """Create Group Role

     Creates a role for free. You must own the group or have permission
    to create roles.

    - The new role appears directly above the base Member role, or above
      the auto-assigned role in older groups that have one.
    - Set `rank` from 1 to 255. Some older groups reserve 255 for the
      owner role.
    - The role name must be unique in the group. The text filter checks
      the name and description.

    The request fails if the group is locked, has reached its role
    limit, or another role is being created or moved in the group.

    Args:
        group_id (int):
        body (RobloxGroupsApiModelsRequestCreateRoleSetRequest): A role to create.
        body (RobloxGroupsApiModelsRequestCreateRoleSetRequest): A role to create.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiGroupRoleResponse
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
    body: RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | Unset = UNSET,
) -> Response[Any | RobloxGroupsApiGroupRoleResponse]:
    """Create Group Role

     Creates a role for free. You must own the group or have permission
    to create roles.

    - The new role appears directly above the base Member role, or above
      the auto-assigned role in older groups that have one.
    - Set `rank` from 1 to 255. Some older groups reserve 255 for the
      owner role.
    - The role name must be unique in the group. The text filter checks
      the name and description.

    The request fails if the group is locked, has reached its role
    limit, or another role is being created or moved in the group.

    Args:
        group_id (int):
        body (RobloxGroupsApiModelsRequestCreateRoleSetRequest): A role to create.
        body (RobloxGroupsApiModelsRequestCreateRoleSetRequest): A role to create.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxGroupsApiGroupRoleResponse]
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
    body: RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | RobloxGroupsApiModelsRequestCreateRoleSetRequest
    | Unset = UNSET,
) -> Any | RobloxGroupsApiGroupRoleResponse | None:
    """Create Group Role

     Creates a role for free. You must own the group or have permission
    to create roles.

    - The new role appears directly above the base Member role, or above
      the auto-assigned role in older groups that have one.
    - Set `rank` from 1 to 255. Some older groups reserve 255 for the
      owner role.
    - The role name must be unique in the group. The text filter checks
      the name and description.

    The request fails if the group is locked, has reached its role
    limit, or another role is being created or moved in the group.

    Args:
        group_id (int):
        body (RobloxGroupsApiModelsRequestCreateRoleSetRequest): A role to create.
        body (RobloxGroupsApiModelsRequestCreateRoleSetRequest): A role to create.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxGroupsApiGroupRoleResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            body=body,
        )
    ).parsed
