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
{'x-roblox-deprecated': {'deprecatedDate': '2026-09-21T00:00:00.0000000+00:00', 'description': 'Please use GET v2/avatar/users/{userId}/outfits'}, 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars'}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_api_avatar_models_avatar_filtered_page_response_roblox_api_avatar_models_outfit_model import (
    RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel,
)
from ...types import Unset


def _get_kwargs(
    user_id: int,
    *,
    outfit_type: str | Unset = UNSET,
    page: int | Unset = 1,
    items_per_page: int | Unset = 25,
    is_editable: bool | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(roblox_place_id, Unset):
        headers["Roblox-Place-Id"] = str(roblox_place_id)

    params: dict[str, Any] = {}

    params["outfitType"] = outfit_type

    params["page"] = page

    params["itemsPerPage"] = items_per_page

    params["isEditable"] = is_editable

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://avatar.roblox.com/v1/users/{user_id}/outfits".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel | None:
    if response.status_code == 200:
        response_200 = RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel.from_dict(
            response.json()
        )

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
) -> Response[Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_get_v1_users__userId__outfits"
)
def sync_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    outfit_type: str | Unset = UNSET,
    page: int | Unset = 1,
    items_per_page: int | Unset = 25,
    is_editable: bool | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Response[Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel]:
    """Deprecated, user v2.
    Gets a list of outfits for the specified user.

     Please use GET v2/avatar/users/{userId}/outfits

    Args:
        user_id (int):
        outfit_type (str | Unset):
        page (int | Unset):  Default: 1.
        items_per_page (int | Unset):  Default: 25.
        is_editable (bool | Unset):
        roblox_place_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        outfit_type=outfit_type,
        page=page,
        items_per_page=items_per_page,
        is_editable=is_editable,
        roblox_place_id=roblox_place_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_get_v1_users__userId__outfits"
)
def sync(
    user_id: int,
    *,
    client: AuthenticatedClient,
    outfit_type: str | Unset = UNSET,
    page: int | Unset = 1,
    items_per_page: int | Unset = 25,
    is_editable: bool | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel | None:
    """Deprecated, user v2.
    Gets a list of outfits for the specified user.

     Please use GET v2/avatar/users/{userId}/outfits

    Args:
        user_id (int):
        outfit_type (str | Unset):
        page (int | Unset):  Default: 1.
        items_per_page (int | Unset):  Default: 25.
        is_editable (bool | Unset):
        roblox_place_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        outfit_type=outfit_type,
        page=page,
        items_per_page=items_per_page,
        is_editable=is_editable,
        roblox_place_id=roblox_place_id,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_get_v1_users__userId__outfits"
)
async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    outfit_type: str | Unset = UNSET,
    page: int | Unset = 1,
    items_per_page: int | Unset = 25,
    is_editable: bool | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Response[Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel]:
    """Deprecated, user v2.
    Gets a list of outfits for the specified user.

     Please use GET v2/avatar/users/{userId}/outfits

    Args:
        user_id (int):
        outfit_type (str | Unset):
        page (int | Unset):  Default: 1.
        items_per_page (int | Unset):  Default: 25.
        is_editable (bool | Unset):
        roblox_place_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        outfit_type=outfit_type,
        page=page,
        items_per_page=items_per_page,
        is_editable=is_editable,
        roblox_place_id=roblox_place_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_get_v1_users__userId__outfits"
)
async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient,
    outfit_type: str | Unset = UNSET,
    page: int | Unset = 1,
    items_per_page: int | Unset = 25,
    is_editable: bool | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel | None:
    """Deprecated, user v2.
    Gets a list of outfits for the specified user.

     Please use GET v2/avatar/users/{userId}/outfits

    Args:
        user_id (int):
        outfit_type (str | Unset):
        page (int | Unset):  Default: 1.
        items_per_page (int | Unset):  Default: 25.
        is_editable (bool | Unset):
        roblox_place_id (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiAvatarModelsAvatarFilteredPageResponseRobloxApiAvatarModelsOutfitModel
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            outfit_type=outfit_type,
            page=page,
            items_per_page=items_per_page,
            is_editable=is_editable,
            roblox_place_id=roblox_place_id,
        )
    ).parsed
