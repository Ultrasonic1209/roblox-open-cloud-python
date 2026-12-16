from http import HTTPStatus
from typing import TYPE_CHECKING, Any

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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars'}
"""


from ...models.roblox_api_avatar_models_v4_request_pin_outfit_request_v4 import (
    RobloxApiAvatarModelsV4RequestPinOutfitRequestV4,
)
from ...types import Unset


def _get_kwargs(
    *,
    body: RobloxApiAvatarModelsV4RequestPinOutfitRequestV4
    | RobloxApiAvatarModelsV4RequestPinOutfitRequestV4
    | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(roblox_place_id, Unset):
        headers["Roblox-Place-Id"] = str(roblox_place_id)

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "https://avatar.roblox.com/v4/outfits/pin",
    }

    if isinstance(body, RobloxApiAvatarModelsV4RequestPinOutfitRequestV4):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxApiAvatarModelsV4RequestPinOutfitRequestV4):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
        return None

    if response.status_code == 400:
        return None

    if response.status_code == 401:
        return None

    if response.status_code == 403:
        return None

    if response.status_code == 404:
        return None

    if response.status_code == 409:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxApiAvatarModelsV4RequestPinOutfitRequestV4
    | RobloxApiAvatarModelsV4RequestPinOutfitRequestV4
    | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Response[Any]:
    """Pins an outfit for the authenticated user and universe.

    Args:
        roblox_place_id (int | Unset):
        body (RobloxApiAvatarModelsV4RequestPinOutfitRequestV4): Request body for pinning or
            unpinning an outfit.
        body (RobloxApiAvatarModelsV4RequestPinOutfitRequestV4): Request body for pinning or
            unpinning an outfit.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
        roblox_place_id=roblox_place_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxApiAvatarModelsV4RequestPinOutfitRequestV4
    | RobloxApiAvatarModelsV4RequestPinOutfitRequestV4
    | Unset = UNSET,
    roblox_place_id: int | Unset = UNSET,
) -> Response[Any]:
    """Pins an outfit for the authenticated user and universe.

    Args:
        roblox_place_id (int | Unset):
        body (RobloxApiAvatarModelsV4RequestPinOutfitRequestV4): Request body for pinning or
            unpinning an outfit.
        body (RobloxApiAvatarModelsV4RequestPinOutfitRequestV4): Request body for pinning or
            unpinning an outfit.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
        roblox_place_id=roblox_place_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
