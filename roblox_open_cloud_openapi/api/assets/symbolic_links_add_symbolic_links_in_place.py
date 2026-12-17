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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.place:write'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Places'}
"""


from ...models.add_or_replace_symbolic_links_in_place_request import AddOrReplaceSymbolicLinksInPlaceRequest
from ...types import Unset


def _get_kwargs(
    place_id: int,
    *,
    body: AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/packages-api/v1/places/{place_id}/packages".format(
            place_id=quote(str(place_id), safe=""),
        ),
    }

    if isinstance(body, AddOrReplaceSymbolicLinksInPlaceRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, AddOrReplaceSymbolicLinksInPlaceRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, AddOrReplaceSymbolicLinksInPlaceRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, AddOrReplaceSymbolicLinksInPlaceRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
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
    place_id: int,
    *,
    client: AuthenticatedClient,
    body: AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | Unset = UNSET,
) -> Response[Any]:
    """Adds symbolic links to a place with provided asset Ids of packages. If provided asset Ids already
    exist in the place, it will be unchanged.

    Args:
        place_id (int):
        body (AddOrReplaceSymbolicLinksInPlaceRequest | Unset): Request model to add / replace
            symbolic links in a place.
        body (AddOrReplaceSymbolicLinksInPlaceRequest | Unset): Request model to add / replace
            symbolic links in a place.
        body (AddOrReplaceSymbolicLinksInPlaceRequest | Unset): Request model to add / replace
            symbolic links in a place.
        body (AddOrReplaceSymbolicLinksInPlaceRequest | Unset): Request model to add / replace
            symbolic links in a place.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        place_id=place_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    place_id: int,
    *,
    client: AuthenticatedClient,
    body: AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | AddOrReplaceSymbolicLinksInPlaceRequest
    | Unset = UNSET,
) -> Response[Any]:
    """Adds symbolic links to a place with provided asset Ids of packages. If provided asset Ids already
    exist in the place, it will be unchanged.

    Args:
        place_id (int):
        body (AddOrReplaceSymbolicLinksInPlaceRequest | Unset): Request model to add / replace
            symbolic links in a place.
        body (AddOrReplaceSymbolicLinksInPlaceRequest | Unset): Request model to add / replace
            symbolic links in a place.
        body (AddOrReplaceSymbolicLinksInPlaceRequest | Unset): Request model to add / replace
            symbolic links in a place.
        body (AddOrReplaceSymbolicLinksInPlaceRequest | Unset): Request model to add / replace
            symbolic links in a place.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        place_id=place_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
