from http import HTTPStatus
from typing import TYPE_CHECKING, Any, cast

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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 300}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 5000}}, 'x-roblox-scopes': [{'name': 'feedback.vote:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.category_type import CategoryType
from ...models.get_vote_response_type_0 import GetVoteResponseType0


def _get_kwargs(
    *,
    asset_id: int,
    asset_type: CategoryType,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["assetId"] = asset_id

    json_asset_type = asset_type.value
    params["assetType"] = json_asset_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/toolbox-service/v1/voting/vote",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetVoteResponseType0 | None | None:
    if response.status_code == 200:

        def _parse_response_200(data: object) -> GetVoteResponseType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_get_vote_response_type_0 = GetVoteResponseType0.from_dict(data)

                return componentsschemas_get_vote_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetVoteResponseType0 | None, data)

        response_200 = _parse_response_200(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetVoteResponseType0 | None]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    asset_id: int,
    asset_type: CategoryType,
) -> Response[GetVoteResponseType0 | None]:
    """Used to check if the vote exists

     Returns the vote of the authenticated user, never another user's: the signed-in user for cookie
    sessions,
    the owner of a user-owned API key, or the user who authorized the app for OAuth 2.0.
    Group-owned API keys can't be granted the feedback.vote:read scope, so they can't call this
    endpoint.

    Args:
        asset_id (int):
        asset_type (CategoryType): Category Type for querying.
            Enum values match Roblox.Platform.Assets.AssetType.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetVoteResponseType0 | None]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        asset_type=asset_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    asset_id: int,
    asset_type: CategoryType,
) -> GetVoteResponseType0 | None | None:
    """Used to check if the vote exists

     Returns the vote of the authenticated user, never another user's: the signed-in user for cookie
    sessions,
    the owner of a user-owned API key, or the user who authorized the app for OAuth 2.0.
    Group-owned API keys can't be granted the feedback.vote:read scope, so they can't call this
    endpoint.

    Args:
        asset_id (int):
        asset_type (CategoryType): Category Type for querying.
            Enum values match Roblox.Platform.Assets.AssetType.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetVoteResponseType0 | None
    """

    return sync_detailed(
        client=client,
        asset_id=asset_id,
        asset_type=asset_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    asset_id: int,
    asset_type: CategoryType,
) -> Response[GetVoteResponseType0 | None]:
    """Used to check if the vote exists

     Returns the vote of the authenticated user, never another user's: the signed-in user for cookie
    sessions,
    the owner of a user-owned API key, or the user who authorized the app for OAuth 2.0.
    Group-owned API keys can't be granted the feedback.vote:read scope, so they can't call this
    endpoint.

    Args:
        asset_id (int):
        asset_type (CategoryType): Category Type for querying.
            Enum values match Roblox.Platform.Assets.AssetType.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetVoteResponseType0 | None]
    """

    kwargs = _get_kwargs(
        asset_id=asset_id,
        asset_type=asset_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    asset_id: int,
    asset_type: CategoryType,
) -> GetVoteResponseType0 | None | None:
    """Used to check if the vote exists

     Returns the vote of the authenticated user, never another user's: the signed-in user for cookie
    sessions,
    the owner of a user-owned API key, or the user who authorized the app for OAuth 2.0.
    Group-owned API keys can't be granted the feedback.vote:read scope, so they can't call this
    endpoint.

    Args:
        asset_id (int):
        asset_type (CategoryType): Category Type for querying.
            Enum values match Roblox.Platform.Assets.AssetType.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetVoteResponseType0 | None
    """

    return (
        await asyncio_detailed(
            client=client,
            asset_id=asset_id,
            asset_type=asset_type,
        )
    ).parsed
