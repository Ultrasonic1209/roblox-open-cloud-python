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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes', 'x-roblox-recommended-alternatives': [{'url': 'https://develop.roblox.com/v2/universes/{universeId}/configuration', 'httpMethod': 'PATCH', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/universes#develop_patch_v2_universes__universeId__configuration'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_api_develop_models_universe_settings_request import RobloxApiDevelopModelsUniverseSettingsRequest
from ...models.roblox_api_develop_models_universe_settings_response import (
    RobloxApiDevelopModelsUniverseSettingsResponse,
)


def _get_kwargs(
    universe_id: int,
    *,
    body: RobloxApiDevelopModelsUniverseSettingsRequest | RobloxApiDevelopModelsUniverseSettingsRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "https://develop.roblox.com/v1/universes/{universe_id}/configuration".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    if isinstance(body, RobloxApiDevelopModelsUniverseSettingsRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxApiDevelopModelsUniverseSettingsRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxApiDevelopModelsUniverseSettingsResponse | None:
    if response.status_code == 200:
        response_200 = RobloxApiDevelopModelsUniverseSettingsResponse.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxApiDevelopModelsUniverseSettingsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/universes#develop_patch_v1_universes__universeId__configuration"
)
def sync_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsUniverseSettingsRequest | RobloxApiDevelopModelsUniverseSettingsRequest | Unset = UNSET,
) -> Response[Any | RobloxApiDevelopModelsUniverseSettingsResponse]:
    """Update universe settings for an owned universe.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsUniverseSettingsRequest): Model for UniverseSettings patch
            requests
        body (RobloxApiDevelopModelsUniverseSettingsRequest): Model for UniverseSettings patch
            requests

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiDevelopModelsUniverseSettingsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/universes#develop_patch_v1_universes__universeId__configuration"
)
def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsUniverseSettingsRequest | RobloxApiDevelopModelsUniverseSettingsRequest | Unset = UNSET,
) -> Any | RobloxApiDevelopModelsUniverseSettingsResponse | None:
    """Update universe settings for an owned universe.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsUniverseSettingsRequest): Model for UniverseSettings patch
            requests
        body (RobloxApiDevelopModelsUniverseSettingsRequest): Model for UniverseSettings patch
            requests

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiDevelopModelsUniverseSettingsResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        body=body,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/universes#develop_patch_v1_universes__universeId__configuration"
)
async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsUniverseSettingsRequest | RobloxApiDevelopModelsUniverseSettingsRequest | Unset = UNSET,
) -> Response[Any | RobloxApiDevelopModelsUniverseSettingsResponse]:
    """Update universe settings for an owned universe.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsUniverseSettingsRequest): Model for UniverseSettings patch
            requests
        body (RobloxApiDevelopModelsUniverseSettingsRequest): Model for UniverseSettings patch
            requests

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxApiDevelopModelsUniverseSettingsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/universes#develop_patch_v1_universes__universeId__configuration"
)
async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxApiDevelopModelsUniverseSettingsRequest | RobloxApiDevelopModelsUniverseSettingsRequest | Unset = UNSET,
) -> Any | RobloxApiDevelopModelsUniverseSettingsResponse | None:
    """Update universe settings for an owned universe.

    Args:
        universe_id (int):
        body (RobloxApiDevelopModelsUniverseSettingsRequest): Model for UniverseSettings patch
            requests
        body (RobloxApiDevelopModelsUniverseSettingsRequest): Model for UniverseSettings patch
            requests

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxApiDevelopModelsUniverseSettingsResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            body=body,
        )
    ).parsed
