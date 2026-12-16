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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Metadata'}
"""


from ...models.roblox_client_settings_api_models_response_android_binary_response import (
    RobloxClientSettingsApiModelsResponseAndroidBinaryResponse,
)


def _get_kwargs(
    version: str,
    channel_name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://clientsettings.roblox.com/v2/android-binaries/{version}/channels/{channel_name}".format(
            version=quote(str(version), safe=""),
            channel_name=quote(str(channel_name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> RobloxClientSettingsApiModelsResponseAndroidBinaryResponse | None:
    if response.status_code == 200:
        response_200 = RobloxClientSettingsApiModelsResponseAndroidBinaryResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[RobloxClientSettingsApiModelsResponseAndroidBinaryResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    version: str,
    channel_name: str,
    *,
    client: AuthenticatedClient,
) -> Response[RobloxClientSettingsApiModelsResponseAndroidBinaryResponse]:
    """Retrieve the Android binary information for a given version and channel name.

    Args:
        version (str):
        channel_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxClientSettingsApiModelsResponseAndroidBinaryResponse]
    """

    kwargs = _get_kwargs(
        version=version,
        channel_name=channel_name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    version: str,
    channel_name: str,
    *,
    client: AuthenticatedClient,
) -> RobloxClientSettingsApiModelsResponseAndroidBinaryResponse | None:
    """Retrieve the Android binary information for a given version and channel name.

    Args:
        version (str):
        channel_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxClientSettingsApiModelsResponseAndroidBinaryResponse
    """

    return sync_detailed(
        version=version,
        channel_name=channel_name,
        client=client,
    ).parsed


async def asyncio_detailed(
    version: str,
    channel_name: str,
    *,
    client: AuthenticatedClient,
) -> Response[RobloxClientSettingsApiModelsResponseAndroidBinaryResponse]:
    """Retrieve the Android binary information for a given version and channel name.

    Args:
        version (str):
        channel_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[RobloxClientSettingsApiModelsResponseAndroidBinaryResponse]
    """

    kwargs = _get_kwargs(
        version=version,
        channel_name=channel_name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    version: str,
    channel_name: str,
    *,
    client: AuthenticatedClient,
) -> RobloxClientSettingsApiModelsResponseAndroidBinaryResponse | None:
    """Retrieve the Android binary information for a given version and channel name.

    Args:
        version (str):
        channel_name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        RobloxClientSettingsApiModelsResponseAndroidBinaryResponse
    """

    return (
        await asyncio_detailed(
            version=version,
            channel_name=channel_name,
            client=client,
        )
    ).parsed
