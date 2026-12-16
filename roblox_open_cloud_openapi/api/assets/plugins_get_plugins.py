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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'studio.plugin:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.plugin_response_api_list_response import PluginResponseApiListResponse
from ...types import Unset


def _get_kwargs(
    *,
    plugin_ids: list[int] | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_plugin_ids: list[int] | Unset = UNSET
    if not isinstance(plugin_ids, Unset):
        json_plugin_ids = plugin_ids

    params["pluginIds"] = json_plugin_ids

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/studio-plugin-api/v1/plugins",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | PluginResponseApiListResponse | None:
    if response.status_code == 200:
        response_200 = PluginResponseApiListResponse.from_dict(response.text)

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | PluginResponseApiListResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    plugin_ids: list[int] | Unset = UNSET,
) -> Response[Any | PluginResponseApiListResponse]:
    """Gets plugin details by ids.

     Returns metadata for the requested third-party plugins.

    Args:
        plugin_ids (list[int] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PluginResponseApiListResponse]
    """

    kwargs = _get_kwargs(
        plugin_ids=plugin_ids,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    plugin_ids: list[int] | Unset = UNSET,
) -> Any | PluginResponseApiListResponse | None:
    """Gets plugin details by ids.

     Returns metadata for the requested third-party plugins.

    Args:
        plugin_ids (list[int] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PluginResponseApiListResponse
    """

    return sync_detailed(
        client=client,
        plugin_ids=plugin_ids,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    plugin_ids: list[int] | Unset = UNSET,
) -> Response[Any | PluginResponseApiListResponse]:
    """Gets plugin details by ids.

     Returns metadata for the requested third-party plugins.

    Args:
        plugin_ids (list[int] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | PluginResponseApiListResponse]
    """

    kwargs = _get_kwargs(
        plugin_ids=plugin_ids,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    plugin_ids: list[int] | Unset = UNSET,
) -> Any | PluginResponseApiListResponse | None:
    """Gets plugin details by ids.

     Returns metadata for the requested third-party plugins.

    Args:
        plugin_ids (list[int] | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | PluginResponseApiListResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            plugin_ids=plugin_ids,
        )
    ).parsed
