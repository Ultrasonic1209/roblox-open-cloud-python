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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'SECOND', 'maxInPeriod': 5}, 'perOauth2Authorization': {'period': 'SECOND', 'maxInPeriod': 5}, 'perIpApiKeyOverride': {'period': 'SECOND', 'maxInPeriod': 5}, 'perIpOauth2Override': {'period': 'SECOND', 'maxInPeriod': 5}}, 'x-roblox-scopes': [{'name': 'game-pass:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Game passes'}
"""


from ...models.get_sales_limit_info_response import GetSalesLimitInfoResponse


def _get_kwargs(
    universeid: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/game-passes/v1/game-passes/universes/{universeid}/sales-limit".format(
            universeid=quote(str(universeid), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> GetSalesLimitInfoResponse | None:
    if response.status_code == 200:
        response_200 = GetSalesLimitInfoResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[GetSalesLimitInfoResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universeid: int,
    *,
    client: AuthenticatedClient,
) -> Response[GetSalesLimitInfoResponse]:
    """Checks if a game pass can be put on sale

    Args:
        universeid (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSalesLimitInfoResponse]
    """

    kwargs = _get_kwargs(
        universeid=universeid,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universeid: int,
    *,
    client: AuthenticatedClient,
) -> GetSalesLimitInfoResponse | None:
    """Checks if a game pass can be put on sale

    Args:
        universeid (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSalesLimitInfoResponse
    """

    return sync_detailed(
        universeid=universeid,
        client=client,
    ).parsed


async def asyncio_detailed(
    universeid: int,
    *,
    client: AuthenticatedClient,
) -> Response[GetSalesLimitInfoResponse]:
    """Checks if a game pass can be put on sale

    Args:
        universeid (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetSalesLimitInfoResponse]
    """

    kwargs = _get_kwargs(
        universeid=universeid,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universeid: int,
    *,
    client: AuthenticatedClient,
) -> GetSalesLimitInfoResponse | None:
    """Checks if a game pass can be put on sale

    Args:
        universeid (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetSalesLimitInfoResponse
    """

    return (
        await asyncio_detailed(
            universeid=universeid,
            client=client,
        )
    ).parsed
