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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpOauth2Override': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'creator-store:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}}
"""


from ...types import Unset


def _get_kwargs(
    *,
    locale: str | Unset = UNSET,
    place_id: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["locale"] = locale

    json_place_id: int | None | Unset
    if isinstance(place_id, Unset):
        json_place_id = UNSET
    else:
        json_place_id = place_id
    params["placeId"] = json_place_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/toolbox-service/v2/home/configuration",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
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
    locale: str | Unset = UNSET,
    place_id: int | None | Unset = UNSET,
) -> Response[Any]:
    """Fetches the consolidated v2 home configuration: the frontend taxonomy
    tree (navigation, swimlanes, layout, and bottom-grid hints) from
    `Resources/SubcategoriesTaxonomyV2.jsonc`. Display names are
    localized for the requested locale.

    Args:
        locale (str | Unset):
        place_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        locale=locale,
        place_id=place_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    locale: str | Unset = UNSET,
    place_id: int | None | Unset = UNSET,
) -> Response[Any]:
    """Fetches the consolidated v2 home configuration: the frontend taxonomy
    tree (navigation, swimlanes, layout, and bottom-grid hints) from
    `Resources/SubcategoriesTaxonomyV2.jsonc`. Display names are
    localized for the requested locale.

    Args:
        locale (str | Unset):
        place_id (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        locale=locale,
        place_id=place_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
