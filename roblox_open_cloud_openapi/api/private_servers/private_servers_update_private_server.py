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
from ...types import UNSET, Response

"""
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Private servers'}
"""


from ...models.private_server_response import PrivateServerResponse
from ...models.private_server_update_request import PrivateServerUpdateRequest
from ...types import Unset


def _get_kwargs(
    id: int,
    *,
    body: PrivateServerUpdateRequest | PrivateServerUpdateRequest | PrivateServerUpdateRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://games.roblox.com/v1/vip-servers/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    if isinstance(body, PrivateServerUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PrivateServerUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, PrivateServerUpdateRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> PrivateServerResponse | None:
    if response.status_code == 200:
        response_200 = PrivateServerResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[PrivateServerResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PrivateServerUpdateRequest | PrivateServerUpdateRequest | PrivateServerUpdateRequest | Unset = UNSET,
) -> Response[PrivateServerResponse]:
    """Updates private server

    Args:
        id (int):
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PrivateServerResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PrivateServerUpdateRequest | PrivateServerUpdateRequest | PrivateServerUpdateRequest | Unset = UNSET,
) -> PrivateServerResponse | None:
    """Updates private server

    Args:
        id (int):
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PrivateServerResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PrivateServerUpdateRequest | PrivateServerUpdateRequest | PrivateServerUpdateRequest | Unset = UNSET,
) -> Response[PrivateServerResponse]:
    """Updates private server

    Args:
        id (int):
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PrivateServerResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: int,
    *,
    client: AuthenticatedClient,
    body: PrivateServerUpdateRequest | PrivateServerUpdateRequest | PrivateServerUpdateRequest | Unset = UNSET,
) -> PrivateServerResponse | None:
    """Updates private server

    Args:
        id (int):
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.
        body (PrivateServerUpdateRequest | Unset): Request model to update a private server.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PrivateServerResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
