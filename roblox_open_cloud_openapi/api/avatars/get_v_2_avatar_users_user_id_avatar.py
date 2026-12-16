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
{'x-roblox-deprecated': {'deprecatedDate': '2026-09-21T00:00:00.0000000+00:00', 'description': 'Please use GET v4/avatar/users/{userId}'}, 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_api_avatar_models_avatar_model_v3 import RobloxApiAvatarModelsAvatarModelV3
from ...types import Unset


def _get_kwargs(
    user_id: int,
    *,
    check_asset_availability: bool | Unset = False,
    roblox_place_id: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(roblox_place_id, Unset):
        headers["Roblox-Place-Id"] = str(roblox_place_id)

    params: dict[str, Any] = {}

    params["checkAssetAvailability"] = check_asset_availability

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://avatar.roblox.com/v2/avatar/users/{user_id}/avatar".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxApiAvatarModelsAvatarModelV3 | None:
    if response.status_code == 200:
        response_200 = RobloxApiAvatarModelsAvatarModelV3.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxApiAvatarModelsAvatarModelV3]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_get_v2_avatar_users__userId__avatar"
)
def sync_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    check_asset_availability: bool | Unset = False,
    roblox_place_id: int | Unset = UNSET,
) -> Response[Any | RobloxApiAvatarModelsAvatarModelV3]:
    """Returns details about a specified user's avatar.

     Includes assets, bodycolors, and playerAvatarType.

    Please use GET v4/avatar/users/{userId}

    Args:
        user_id (int):
        check_asset_availability (bool | Unset):  Default: False.
        roblox_place_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiAvatarModelsAvatarModelV3]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        check_asset_availability=check_asset_availability,
        roblox_place_id=roblox_place_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_get_v2_avatar_users__userId__avatar"
)
def sync(
    user_id: int,
    *,
    client: AuthenticatedClient,
    check_asset_availability: bool | Unset = False,
    roblox_place_id: int | Unset = UNSET,
) -> Any | RobloxApiAvatarModelsAvatarModelV3 | None:
    """Returns details about a specified user's avatar.

     Includes assets, bodycolors, and playerAvatarType.

    Please use GET v4/avatar/users/{userId}

    Args:
        user_id (int):
        check_asset_availability (bool | Unset):  Default: False.
        roblox_place_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiAvatarModelsAvatarModelV3
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        check_asset_availability=check_asset_availability,
        roblox_place_id=roblox_place_id,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_get_v2_avatar_users__userId__avatar"
)
async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    check_asset_availability: bool | Unset = False,
    roblox_place_id: int | Unset = UNSET,
) -> Response[Any | RobloxApiAvatarModelsAvatarModelV3]:
    """Returns details about a specified user's avatar.

     Includes assets, bodycolors, and playerAvatarType.

    Please use GET v4/avatar/users/{userId}

    Args:
        user_id (int):
        check_asset_availability (bool | Unset):  Default: False.
        roblox_place_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiAvatarModelsAvatarModelV3]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        check_asset_availability=check_asset_availability,
        roblox_place_id=roblox_place_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_get_v2_avatar_users__userId__avatar"
)
async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient,
    check_asset_availability: bool | Unset = False,
    roblox_place_id: int | Unset = UNSET,
) -> Any | RobloxApiAvatarModelsAvatarModelV3 | None:
    """Returns details about a specified user's avatar.

     Includes assets, bodycolors, and playerAvatarType.

    Please use GET v4/avatar/users/{userId}

    Args:
        user_id (int):
        check_asset_availability (bool | Unset):  Default: False.
        roblox_place_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiAvatarModelsAvatarModelV3
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            check_asset_availability=check_asset_availability,
            roblox_place_id=roblox_place_id,
        )
    ).parsed
