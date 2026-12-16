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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes', 'x-roblox-alternative-for': [{'httpMethod': 'PATCH', 'path': '/v1/universes/{universeId}/configuration', 'hostname': 'develop.roblox.com'}]}
"""


from ...models.roblox_api_develop_models_universe_settings_request_v2 import (
    RobloxApiDevelopModelsUniverseSettingsRequestV2,
)
from ...models.roblox_api_develop_models_universe_settings_response_v2 import (
    RobloxApiDevelopModelsUniverseSettingsResponseV2,
)


def _get_kwargs(
    universe_id: int,
    *,
    body: RobloxApiDevelopModelsUniverseSettingsRequestV2
    | RobloxApiDevelopModelsUniverseSettingsRequestV2
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://develop.roblox.com/v2/universes/{universe_id}/configuration".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    if isinstance(body, RobloxApiDevelopModelsUniverseSettingsRequestV2):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxApiDevelopModelsUniverseSettingsRequestV2):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxApiDevelopModelsUniverseSettingsResponseV2 | None:
    if response.status_code == 200:
        response_200 = RobloxApiDevelopModelsUniverseSettingsResponseV2.from_dict(response.json())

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

    if response.status_code == 409:
        response_409 = cast(Any, None)
        return response_409

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxApiDevelopModelsUniverseSettingsResponseV2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsUniverseSettingsRequestV2
    | RobloxApiDevelopModelsUniverseSettingsRequestV2
    | Unset = UNSET,
) -> Response[Any | RobloxApiDevelopModelsUniverseSettingsResponseV2]:
    """Update universe settings for an owned universe.
    V2 Contains data for avatar scale and asset override.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsUniverseSettingsRequestV2): Model for UniverseSettings patch
            requests
        body (RobloxApiDevelopModelsUniverseSettingsRequestV2): Model for UniverseSettings patch
            requests

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiDevelopModelsUniverseSettingsResponseV2]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsUniverseSettingsRequestV2
    | RobloxApiDevelopModelsUniverseSettingsRequestV2
    | Unset = UNSET,
) -> Any | RobloxApiDevelopModelsUniverseSettingsResponseV2 | None:
    """Update universe settings for an owned universe.
    V2 Contains data for avatar scale and asset override.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsUniverseSettingsRequestV2): Model for UniverseSettings patch
            requests
        body (RobloxApiDevelopModelsUniverseSettingsRequestV2): Model for UniverseSettings patch
            requests

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiDevelopModelsUniverseSettingsResponseV2
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsUniverseSettingsRequestV2
    | RobloxApiDevelopModelsUniverseSettingsRequestV2
    | Unset = UNSET,
) -> Response[Any | RobloxApiDevelopModelsUniverseSettingsResponseV2]:
    """Update universe settings for an owned universe.
    V2 Contains data for avatar scale and asset override.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsUniverseSettingsRequestV2): Model for UniverseSettings patch
            requests
        body (RobloxApiDevelopModelsUniverseSettingsRequestV2): Model for UniverseSettings patch
            requests

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiDevelopModelsUniverseSettingsResponseV2]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsUniverseSettingsRequestV2
    | RobloxApiDevelopModelsUniverseSettingsRequestV2
    | Unset = UNSET,
) -> Any | RobloxApiDevelopModelsUniverseSettingsResponseV2 | None:
    """Update universe settings for an owned universe.
    V2 Contains data for avatar scale and asset override.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsUniverseSettingsRequestV2): Model for UniverseSettings patch
            requests
        body (RobloxApiDevelopModelsUniverseSettingsRequestV2): Model for UniverseSettings patch
            requests

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiDevelopModelsUniverseSettingsResponseV2
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            body=body,
        )
    ).parsed
