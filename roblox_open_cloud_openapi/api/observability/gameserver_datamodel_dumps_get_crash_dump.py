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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 500}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 500}}, 'x-roblox-scopes': [{'name': 'universe.crash-dump:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Observability'}
"""


from ...models.gin_h import GinH


def _get_kwargs(
    dump_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/gameserver-datamodel-dumps/v1/crash-dumps/{dump_id}".format(
            dump_id=quote(str(dump_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> GinH | None:
    if response.status_code == 200:
        response_200 = GinH.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = GinH.from_dict(response.json())

        return response_400

    if response.status_code == 503:
        response_503 = GinH.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[GinH]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    dump_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[GinH]:
    """Get a specific crash dump

     Returns the full JSON crash dump for the given ID.

    Args:
        dump_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GinH]
    """

    kwargs = _get_kwargs(
        dump_id=dump_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dump_id: str,
    *,
    client: AuthenticatedClient,
) -> GinH | None:
    """Get a specific crash dump

     Returns the full JSON crash dump for the given ID.

    Args:
        dump_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GinH
    """

    return sync_detailed(
        dump_id=dump_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    dump_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[GinH]:
    """Get a specific crash dump

     Returns the full JSON crash dump for the given ID.

    Args:
        dump_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GinH]
    """

    kwargs = _get_kwargs(
        dump_id=dump_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dump_id: str,
    *,
    client: AuthenticatedClient,
) -> GinH | None:
    """Get a specific crash dump

     Returns the full JSON crash dump for the given ID.

    Args:
        dump_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GinH
    """

    return (
        await asyncio_detailed(
            dump_id=dump_id,
            client=client,
        )
    ).parsed
