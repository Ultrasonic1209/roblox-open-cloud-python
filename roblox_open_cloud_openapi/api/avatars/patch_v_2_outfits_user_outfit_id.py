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
{'x-roblox-deprecated': {'deprecatedDate': '2026-09-21T00:00:00.0000000+00:00', 'description': 'Please use PATCH v4/outfits/{outfitId}'}, 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars', 'x-roblox-recommended-alternatives': [{'url': 'https://avatar.roblox.com/v3/outfits/{userOutfitId}', 'httpMethod': 'PATCH', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_patch_v3_outfits__userOutfitId_'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_api_avatar_models_outfit_model import RobloxApiAvatarModelsOutfitModel
from ...models.roblox_api_avatar_models_outfit_update_model_v2 import RobloxApiAvatarModelsOutfitUpdateModelV2
from ...types import Unset


def _get_kwargs(
    user_outfit_id: int,
    *,
    body: RobloxApiAvatarModelsOutfitUpdateModelV2 | RobloxApiAvatarModelsOutfitUpdateModelV2 | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(roblox_place_id, Unset):
        headers["Roblox-Place-Id"] = str(roblox_place_id)

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://avatar.roblox.com/v2/outfits/{user_outfit_id}".format(
            user_outfit_id=quote(str(user_outfit_id), safe=""),
        ),
    }

    if isinstance(body, RobloxApiAvatarModelsOutfitUpdateModelV2):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxApiAvatarModelsOutfitUpdateModelV2):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxApiAvatarModelsOutfitModel | None:
    if response.status_code == 200:
        response_200 = RobloxApiAvatarModelsOutfitModel.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxApiAvatarModelsOutfitModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_patch_v2_outfits__userOutfitId_"
)
def sync_detailed(
    user_outfit_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiAvatarModelsOutfitUpdateModelV2 | RobloxApiAvatarModelsOutfitUpdateModelV2 | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Response[Any | RobloxApiAvatarModelsOutfitModel]:
    """Updates the contents of an outfit.

     Fails if the user does not own any of the assetIds or if they are not wearable asset types.
    Accepts partial updates.

    Please use PATCH v4/outfits/{outfitId}

    Args:
        user_outfit_id (int):
        roblox_place_id (int | Unset):
        body (RobloxApiAvatarModelsOutfitUpdateModelV2): A model containing details needed to
            update or create an outfit
        body (RobloxApiAvatarModelsOutfitUpdateModelV2): A model containing details needed to
            update or create an outfit

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiAvatarModelsOutfitModel]
    """

    kwargs = _get_kwargs(
        user_outfit_id=user_outfit_id,
        body=body,
        roblox_place_id=roblox_place_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_patch_v2_outfits__userOutfitId_"
)
def sync(
    user_outfit_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiAvatarModelsOutfitUpdateModelV2 | RobloxApiAvatarModelsOutfitUpdateModelV2 | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Any | RobloxApiAvatarModelsOutfitModel | None:
    """Updates the contents of an outfit.

     Fails if the user does not own any of the assetIds or if they are not wearable asset types.
    Accepts partial updates.

    Please use PATCH v4/outfits/{outfitId}

    Args:
        user_outfit_id (int):
        roblox_place_id (int | Unset):
        body (RobloxApiAvatarModelsOutfitUpdateModelV2): A model containing details needed to
            update or create an outfit
        body (RobloxApiAvatarModelsOutfitUpdateModelV2): A model containing details needed to
            update or create an outfit

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiAvatarModelsOutfitModel
    """

    return sync_detailed(
        user_outfit_id=user_outfit_id,
        client=client,
        body=body,
        roblox_place_id=roblox_place_id,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_patch_v2_outfits__userOutfitId_"
)
async def asyncio_detailed(
    user_outfit_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiAvatarModelsOutfitUpdateModelV2 | RobloxApiAvatarModelsOutfitUpdateModelV2 | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Response[Any | RobloxApiAvatarModelsOutfitModel]:
    """Updates the contents of an outfit.

     Fails if the user does not own any of the assetIds or if they are not wearable asset types.
    Accepts partial updates.

    Please use PATCH v4/outfits/{outfitId}

    Args:
        user_outfit_id (int):
        roblox_place_id (int | Unset):
        body (RobloxApiAvatarModelsOutfitUpdateModelV2): A model containing details needed to
            update or create an outfit
        body (RobloxApiAvatarModelsOutfitUpdateModelV2): A model containing details needed to
            update or create an outfit

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiAvatarModelsOutfitModel]
    """

    kwargs = _get_kwargs(
        user_outfit_id=user_outfit_id,
        body=body,
        roblox_place_id=roblox_place_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/avatars#avatar_patch_v2_outfits__userOutfitId_"
)
async def asyncio(
    user_outfit_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiAvatarModelsOutfitUpdateModelV2 | RobloxApiAvatarModelsOutfitUpdateModelV2 | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Any | RobloxApiAvatarModelsOutfitModel | None:
    """Updates the contents of an outfit.

     Fails if the user does not own any of the assetIds or if they are not wearable asset types.
    Accepts partial updates.

    Please use PATCH v4/outfits/{outfitId}

    Args:
        user_outfit_id (int):
        roblox_place_id (int | Unset):
        body (RobloxApiAvatarModelsOutfitUpdateModelV2): A model containing details needed to
            update or create an outfit
        body (RobloxApiAvatarModelsOutfitUpdateModelV2): A model containing details needed to
            update or create an outfit

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiAvatarModelsOutfitModel
    """

    return (
        await asyncio_detailed(
            user_outfit_id=user_outfit_id,
            client=client,
            body=body,
            roblox_place_id=roblox_place_id,
        )
    ).parsed
