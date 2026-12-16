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
{'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 30}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 30}}, 'x-roblox-scopes': [{'name': 'universe-places:write', 'targetResourceSpecifier': 'v1', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Places'}
"""


from ...models.create_place_version_operation_response import CreatePlaceVersionOperationResponse
from ...types import File, Unset


def _get_kwargs(
    universe_id: int,
    place_id: int,
    *,
    body: File,
    version_type: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["versionType"] = version_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/universes/v1/{universe_id}/places/{place_id}/versions".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["content"] = body.payload
    headers["Content-Type"] = "application/octet-stream"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CreatePlaceVersionOperationResponse | None:
    if response.status_code == 200:
        response_200 = CreatePlaceVersionOperationResponse.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | CreatePlaceVersionOperationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    place_id: int,
    *,
    client: AuthenticatedClient,
    body: File,
    version_type: str | Unset = UNSET,
) -> Response[Any | CreatePlaceVersionOperationResponse]:
    """Publish a Place

     Publish a new place or update an existing place with a new version. Provide a RBXL or RBXLX file in
    the data-binary.

    Args:
        universe_id (int):
        place_id (int):
        version_type (str | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreatePlaceVersionOperationResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        body=body,
        version_type=version_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    place_id: int,
    *,
    client: AuthenticatedClient,
    body: File,
    version_type: str | Unset = UNSET,
) -> Any | CreatePlaceVersionOperationResponse | None:
    """Publish a Place

     Publish a new place or update an existing place with a new version. Provide a RBXL or RBXLX file in
    the data-binary.

    Args:
        universe_id (int):
        place_id (int):
        version_type (str | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreatePlaceVersionOperationResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        client=client,
        body=body,
        version_type=version_type,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    place_id: int,
    *,
    client: AuthenticatedClient,
    body: File,
    version_type: str | Unset = UNSET,
) -> Response[Any | CreatePlaceVersionOperationResponse]:
    """Publish a Place

     Publish a new place or update an existing place with a new version. Provide a RBXL or RBXLX file in
    the data-binary.

    Args:
        universe_id (int):
        place_id (int):
        version_type (str | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CreatePlaceVersionOperationResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        body=body,
        version_type=version_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    place_id: int,
    *,
    client: AuthenticatedClient,
    body: File,
    version_type: str | Unset = UNSET,
) -> Any | CreatePlaceVersionOperationResponse | None:
    """Publish a Place

     Publish a new place or update an existing place with a new version. Provide a RBXL or RBXLX file in
    the data-binary.

    Args:
        universe_id (int):
        place_id (int):
        version_type (str | Unset):
        body (File):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CreatePlaceVersionOperationResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            client=client,
            body=body,
            version_type=version_type,
        )
    ).parsed
