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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 50}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 5000}}, 'x-roblox-scopes': [{'name': 'marketplace.look:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Avatars'}
"""


from ...models.get_look_detail_response_v2 import GetLookDetailResponseV2


def _get_kwargs(
    outfit_id: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/look-api/v2/looks/by-outfit/{outfit_id}".format(
            outfit_id=quote(str(outfit_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetLookDetailResponseV2 | None:
    if response.status_code == 200:
        response_200 = GetLookDetailResponseV2.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetLookDetailResponseV2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    outfit_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[GetLookDetailResponseV2]:
    """Gets the details of the look made from an outfit.

    Args:
        outfit_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetLookDetailResponseV2]
    """

    kwargs = _get_kwargs(
        outfit_id=outfit_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    outfit_id: int,
    *,
    client: AuthenticatedClient,
) -> GetLookDetailResponseV2 | None:
    """Gets the details of the look made from an outfit.

    Args:
        outfit_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetLookDetailResponseV2
    """

    return sync_detailed(
        outfit_id=outfit_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    outfit_id: int,
    *,
    client: AuthenticatedClient,
) -> Response[GetLookDetailResponseV2]:
    """Gets the details of the look made from an outfit.

    Args:
        outfit_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetLookDetailResponseV2]
    """

    kwargs = _get_kwargs(
        outfit_id=outfit_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    outfit_id: int,
    *,
    client: AuthenticatedClient,
) -> GetLookDetailResponseV2 | None:
    """Gets the details of the look made from an outfit.

    Args:
        outfit_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetLookDetailResponseV2
    """

    return (
        await asyncio_detailed(
            outfit_id=outfit_id,
            client=client,
        )
    ).parsed
