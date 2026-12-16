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
{'x-roblox-rate-limits': {'description': 'User Restrictions are subject to the additional rate limits, applied per universe\n\n* Get User Restriction: 50 req/s\n* List User Restrictions: 50 req/s\n* Update User Restrictions: 10 req/s\n* List User Restriction Logs: 50 req/s\n\nAdditionally, we impose the following rate limit for the same user within a universe:\n\n* Update User Restriction: 10 req/5 min\n\nFor example, Update User Restriction may not be called for user 123 more than ten times every five minutes.\nThis is distinct from a rate limit of one call per 30 seconds, since it allows for occasional bursts of activity.', 'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 150}, 'perOauth2Authorization': {'period': 'SECOND', 'maxInPeriod': 30}}, 'x-roblox-stability': 'BETA', 'x-roblox-scopes': [{'name': 'universe.user-restriction:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Bans and blocks'}
"""


from ...models.roblox_open_cloud_cloud_v2_user_restriction import RobloxOpenCloudCloudV2UserRestriction


def _get_kwargs(
    universe_id: str,
    place_id: str,
    user_restriction_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/universes/{universe_id}/places/{place_id}/user-restrictions/{user_restriction_id}".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            user_restriction_id=quote(str(user_restriction_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RobloxOpenCloudCloudV2UserRestriction | None:
    if response.status_code == 200:
        response_200 = RobloxOpenCloudCloudV2UserRestriction.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RobloxOpenCloudCloudV2UserRestriction]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: str,
    place_id: str,
    user_restriction_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[RobloxOpenCloudCloudV2UserRestriction]:
    """Get User Restriction

     Get the user restriction.

    Args:
        universe_id (str):
        place_id (str):
        user_restriction_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxOpenCloudCloudV2UserRestriction]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        user_restriction_id=user_restriction_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    place_id: str,
    user_restriction_id: str,
    *,
    client: AuthenticatedClient,
) -> RobloxOpenCloudCloudV2UserRestriction | None:
    """Get User Restriction

     Get the user restriction.

    Args:
        universe_id (str):
        place_id (str):
        user_restriction_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxOpenCloudCloudV2UserRestriction
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        user_restriction_id=user_restriction_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    place_id: str,
    user_restriction_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[RobloxOpenCloudCloudV2UserRestriction]:
    """Get User Restriction

     Get the user restriction.

    Args:
        universe_id (str):
        place_id (str):
        user_restriction_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxOpenCloudCloudV2UserRestriction]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        user_restriction_id=user_restriction_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    place_id: str,
    user_restriction_id: str,
    *,
    client: AuthenticatedClient,
) -> RobloxOpenCloudCloudV2UserRestriction | None:
    """Get User Restriction

     Get the user restriction.

    Args:
        universe_id (str):
        place_id (str):
        user_restriction_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxOpenCloudCloudV2UserRestriction
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            user_restriction_id=user_restriction_id,
            client=client,
        )
    ).parsed
