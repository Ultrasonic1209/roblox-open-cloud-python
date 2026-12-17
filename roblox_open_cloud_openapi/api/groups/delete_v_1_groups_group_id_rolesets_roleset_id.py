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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'group.role:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Groups'}
"""


from ...models.roblox_web_web_api_api_empty_response_model import RobloxWebWebAPIApiEmptyResponseModel


def _get_kwargs(
    group_id: int,
    roleset_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "https://groups.roblox.com/v1/groups/{group_id}/rolesets/{roleset_id}".format(
            group_id=quote(str(group_id), safe=""),
            roleset_id=quote(str(roleset_id), safe=""),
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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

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
    roleset_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    """Deletes a role from a group. Only the group owner or a user with permission to delete roles can call
    it. Unless the caller is the owner, the role must be below the highest role of the caller in the
    role list.
    The Guest and base Member roles cannot be deleted. In older groups, the owner role cannot be deleted
    either. Callers get an error when the group would have too few roles left, or when the group is
    locked.
    If another role delete in the group is in progress, the role is not deleted, and the call returns
    409 or succeeds. Get the roles of the group to confirm.
    A 500 or 504 response does not mean that the delete failed. Get the roles of the group before you
    retry.

    Args:
        group_id (int):
        roleset_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIApiEmptyResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        roleset_id=roleset_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    roleset_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    """Deletes a role from a group. Only the group owner or a user with permission to delete roles can call
    it. Unless the caller is the owner, the role must be below the highest role of the caller in the
    role list.
    The Guest and base Member roles cannot be deleted. In older groups, the owner role cannot be deleted
    either. Callers get an error when the group would have too few roles left, or when the group is
    locked.
    If another role delete in the group is in progress, the role is not deleted, and the call returns
    409 or succeeds. Get the roles of the group to confirm.
    A 500 or 504 response does not mean that the delete failed. Get the roles of the group before you
    retry.

    Args:
        group_id (int):
        roleset_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIApiEmptyResponseModel
    """

    return sync_detailed(
        group_id=group_id,
        roleset_id=roleset_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    roleset_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[Any | RobloxWebWebAPIApiEmptyResponseModel]:
    """Deletes a role from a group. Only the group owner or a user with permission to delete roles can call
    it. Unless the caller is the owner, the role must be below the highest role of the caller in the
    role list.
    The Guest and base Member roles cannot be deleted. In older groups, the owner role cannot be deleted
    either. Callers get an error when the group would have too few roles left, or when the group is
    locked.
    If another role delete in the group is in progress, the role is not deleted, and the call returns
    409 or succeeds. Get the roles of the group to confirm.
    A 500 or 504 response does not mean that the delete failed. Get the roles of the group before you
    retry.

    Args:
        group_id (int):
        roleset_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxWebWebAPIApiEmptyResponseModel]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        roleset_id=roleset_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    roleset_id: int,
    *,
    client: AuthenticatedClient,
) -> Any | RobloxWebWebAPIApiEmptyResponseModel | None:
    """Deletes a role from a group. Only the group owner or a user with permission to delete roles can call
    it. Unless the caller is the owner, the role must be below the highest role of the caller in the
    role list.
    The Guest and base Member roles cannot be deleted. In older groups, the owner role cannot be deleted
    either. Callers get an error when the group would have too few roles left, or when the group is
    locked.
    If another role delete in the group is in progress, the role is not deleted, and the call returns
    409 or succeeds. Get the roles of the group to confirm.
    A 500 or 504 response does not mean that the delete failed. Get the roles of the group before you
    retry.

    Args:
        group_id (int):
        roleset_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxWebWebAPIApiEmptyResponseModel
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            roleset_id=roleset_id,
            client=client,
        )
    ).parsed
