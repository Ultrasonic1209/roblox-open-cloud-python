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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Metadata'}
"""


from ...models.roblox_client_settings_api_models_response_beta_program_channel_version_response import (
    RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse,
)


def _get_kwargs(
    *,
    program_id: str,
    binary_type: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["programId"] = program_id

    params["binaryType"] = binary_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://clientsettings.roblox.com/v2/beta-program-channel-version",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse | None:
    if response.status_code == 200:
        response_200 = RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    program_id: str,
    binary_type: str,
) -> Response[Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse]:
    """Get the channel and current version guid of a beta program the currently logged in user may use,
    whether or not they are opted in to it.
    Only desktop Studio and Player binary types (MacStudio, WindowsStudio64, MacPlayer, WindowsPlayer)
    are supported for now.

    Args:
        program_id (str):
        binary_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse]
    """

    kwargs = _get_kwargs(
        program_id=program_id,
        binary_type=binary_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    program_id: str,
    binary_type: str,
) -> Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse | None:
    """Get the channel and current version guid of a beta program the currently logged in user may use,
    whether or not they are opted in to it.
    Only desktop Studio and Player binary types (MacStudio, WindowsStudio64, MacPlayer, WindowsPlayer)
    are supported for now.

    Args:
        program_id (str):
        binary_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse
    """

    return sync_detailed(
        client=client,
        program_id=program_id,
        binary_type=binary_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    program_id: str,
    binary_type: str,
) -> Response[Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse]:
    """Get the channel and current version guid of a beta program the currently logged in user may use,
    whether or not they are opted in to it.
    Only desktop Studio and Player binary types (MacStudio, WindowsStudio64, MacPlayer, WindowsPlayer)
    are supported for now.

    Args:
        program_id (str):
        binary_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse]
    """

    kwargs = _get_kwargs(
        program_id=program_id,
        binary_type=binary_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    program_id: str,
    binary_type: str,
) -> Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse | None:
    """Get the channel and current version guid of a beta program the currently logged in user may use,
    whether or not they are opted in to it.
    Only desktop Studio and Player binary types (MacStudio, WindowsStudio64, MacPlayer, WindowsPlayer)
    are supported for now.

    Args:
        program_id (str):
        binary_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxClientSettingsApiModelsResponseBetaProgramChannelVersionResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            program_id=program_id,
            binary_type=binary_type,
        )
    ).parsed
