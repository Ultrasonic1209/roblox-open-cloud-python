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


from ...models.thumbnail_signals_response import ThumbnailSignalsResponse
from ...models.thumbnail_signals_use_case import ThumbnailSignalsUseCase
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    asset_ids: str | Unset = UNSET,
    use_case: ThumbnailSignalsUseCase | Unset = ThumbnailSignalsUseCase.VALUE_1,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["assetIds"] = asset_ids

    json_use_case: int | Unset = UNSET
    if not isinstance(use_case, Unset):
        json_use_case = use_case.value

    params["useCase"] = json_use_case

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/content-quality-api/v1/universes/{universe_id}/thumbnails".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ThumbnailSignalsResponse | None:
    if response.status_code == 200:
        response_200 = ThumbnailSignalsResponse.from_dict(response.json())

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
) -> Response[Any | ThumbnailSignalsResponse]:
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
    asset_ids: str | Unset = UNSET,
    use_case: ThumbnailSignalsUseCase | Unset = ThumbnailSignalsUseCase.VALUE_1,
) -> Response[Any | ThumbnailSignalsResponse]:
    """
    Args:
        universe_id (int):
        asset_ids (str | Unset):
        use_case (ThumbnailSignalsUseCase | Unset):  Default: ThumbnailSignalsUseCase.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ThumbnailSignalsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        asset_ids=asset_ids,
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
    asset_ids: str | Unset = UNSET,
    use_case: ThumbnailSignalsUseCase | Unset = ThumbnailSignalsUseCase.VALUE_1,
) -> Any | ThumbnailSignalsResponse | None:
    """
    Args:
        universe_id (int):
        asset_ids (str | Unset):
        use_case (ThumbnailSignalsUseCase | Unset):  Default: ThumbnailSignalsUseCase.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ThumbnailSignalsResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        asset_ids=asset_ids,
        use_case=use_case,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    asset_ids: str | Unset = UNSET,
    use_case: ThumbnailSignalsUseCase | Unset = ThumbnailSignalsUseCase.VALUE_1,
) -> Response[Any | ThumbnailSignalsResponse]:
    """
    Args:
        universe_id (int):
        asset_ids (str | Unset):
        use_case (ThumbnailSignalsUseCase | Unset):  Default: ThumbnailSignalsUseCase.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ThumbnailSignalsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        asset_ids=asset_ids,
        use_case=use_case,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    asset_ids: str | Unset = UNSET,
    use_case: ThumbnailSignalsUseCase | Unset = ThumbnailSignalsUseCase.VALUE_1,
) -> Any | ThumbnailSignalsResponse | None:
    """
    Args:
        universe_id (int):
        asset_ids (str | Unset):
        use_case (ThumbnailSignalsUseCase | Unset):  Default: ThumbnailSignalsUseCase.VALUE_1.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ThumbnailSignalsResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            asset_ids=asset_ids,
            use_case=use_case,
        )
    ).parsed
