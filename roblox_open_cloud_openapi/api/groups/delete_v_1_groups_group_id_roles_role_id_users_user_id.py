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
from ...types import Response

"""
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'group.membership:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_web_web_api_api_empty_response_model import RobloxWebWebAPIApiEmptyResponseModel


def _get_kwargs(
    group_id: int,
    role_id: int,
    user_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/roles/{role_id}/users/{user_id}".format(
            group_id=quote(str(group_id), safe=""),
            role_id=quote(str(role_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
    }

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

    if response.status_code == 412:
        response_412 = cast(Any, None)
        return response_412

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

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
    role_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    """Remove Role from Group Member

     Removes one role from a member. The member stays in the group and
    keeps their other roles. Removing a member from the group requires a
    separate endpoint.

    - You must own the group or have permission to change member ranks.
      Unless you own the group, the role must rank below your highest
      role.
    - You can't remove the base Member or Guest role.
    - If the member doesn't have the role, the request succeeds without
      changes.

    The request fails if the group is locked or another role change for
    this member is in progress.

    Args:
        group_id (int):
        role_id (int):
        user_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIApiEmptyResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        role_id=role_id,
        user_id=user_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    role_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    """Remove Role from Group Member

     Removes one role from a member. The member stays in the group and
    keeps their other roles. Removing a member from the group requires a
    separate endpoint.

    - You must own the group or have permission to change member ranks.
      Unless you own the group, the role must rank below your highest
      role.
    - You can't remove the base Member or Guest role.
    - If the member doesn't have the role, the request succeeds without
      changes.

    The request fails if the group is locked or another role change for
    this member is in progress.

    Args:
        group_id (int):
        role_id (int):
        user_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIApiEmptyResponseModel
    """

    return sync_detailed(
        group_id=group_id,
        role_id=role_id,
        user_id=user_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    role_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    """Remove Role from Group Member

     Removes one role from a member. The member stays in the group and
    keeps their other roles. Removing a member from the group requires a
    separate endpoint.

    - You must own the group or have permission to change member ranks.
      Unless you own the group, the role must rank below your highest
      role.
    - You can't remove the base Member or Guest role.
    - If the member doesn't have the role, the request succeeds without
      changes.

    The request fails if the group is locked or another role change for
    this member is in progress.

    Args:
        group_id (int):
        role_id (int):
        user_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIApiEmptyResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        role_id=role_id,
        user_id=user_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    role_id: int,
    user_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    """Remove Role from Group Member

     Removes one role from a member. The member stays in the group and
    keeps their other roles. Removing a member from the group requires a
    separate endpoint.

    - You must own the group or have permission to change member ranks.
      Unless you own the group, the role must rank below your highest
      role.
    - You can't remove the base Member or Guest role.
    - If the member doesn't have the role, the request succeeds without
      changes.

    The request fails if the group is locked or another role change for
    this member is in progress.

    Args:
        group_id (int):
        role_id (int):
        user_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIApiEmptyResponseModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            role_id=role_id,
            user_id=user_id,
            client=client,
        )
    ).parsed
