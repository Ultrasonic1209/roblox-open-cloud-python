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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 10}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe.content-quality:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Thumbnail Personalization'}
"""


from ...models.universe_quality_status_response import UniverseQualityStatusResponse
from ...models.universe_quality_status_use_case import UniverseQualityStatusUseCase


def _get_kwargs(
    universe_id: int,
    *,
    use_case: UniverseQualityStatusUseCase,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_use_case = use_case.value
    params["useCase"] = json_use_case

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/content-quality-api/v1/universes/{universe_id}/quality-status".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | UniverseQualityStatusResponse | None:
    if response.status_code == 200:
        response_200 = UniverseQualityStatusResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | UniverseQualityStatusResponse]:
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
    use_case: UniverseQualityStatusUseCase,
) -> Response[Any | UniverseQualityStatusResponse]:
    """
    Args:
        universe_id (int):
        use_case (UniverseQualityStatusUseCase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UniverseQualityStatusResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        use_case=use_case,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    use_case: UniverseQualityStatusUseCase,
) -> Any | UniverseQualityStatusResponse | None:
    """
    Args:
        universe_id (int):
        use_case (UniverseQualityStatusUseCase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UniverseQualityStatusResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        use_case=use_case,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    use_case: UniverseQualityStatusUseCase,
) -> Response[Any | UniverseQualityStatusResponse]:
    """
    Args:
        universe_id (int):
        use_case (UniverseQualityStatusUseCase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | UniverseQualityStatusResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        use_case=use_case,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    use_case: UniverseQualityStatusUseCase,
) -> Any | UniverseQualityStatusResponse | None:
    """
    Args:
        universe_id (int):
        use_case (UniverseQualityStatusUseCase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | UniverseQualityStatusResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            use_case=use_case,
        )
    ).parsed
