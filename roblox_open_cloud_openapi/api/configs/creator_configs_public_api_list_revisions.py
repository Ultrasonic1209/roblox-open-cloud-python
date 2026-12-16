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
{'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 3000}}, 'x-roblox-scopes': [{'name': 'universe:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Configs'}
"""


import datetime

from ...models.action_result import ActionResult
from ...models.list_revisions_response import ListRevisionsResponse
from ...models.repository import Repository
from ...types import Unset


def _get_kwargs(
    universe_id: str,
    repository: Repository,
    *,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    skip: int | Unset = UNSET,
    search_key: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    sort_key: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_start_time: str | Unset = UNSET
    if not isinstance(start_time, Unset):
        json_start_time = start_time.isoformat()
    params["startTime"] = json_start_time

    json_end_time: str | Unset = UNSET
    if not isinstance(end_time, Unset):
        json_end_time = end_time.isoformat()
    params["endTime"] = json_end_time

    params["MaxPageSize"] = max_page_size

    params["Skip"] = skip

    params["SearchKey"] = search_key

    params["SortOrder"] = sort_order

    params["SortKey"] = sort_key

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/creator-configs-public-api/v1/configs/universes/{universe_id}/repositories/{repository}/revisions".format(
            universe_id=quote(str(universe_id), safe=""),
            repository=quote(str(repository), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ActionResult | ListRevisionsResponse | None:
    if response.status_code == 200:
        response_200 = ListRevisionsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ActionResult.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ActionResult.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = ActionResult.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ActionResult | ListRevisionsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: str,
    repository: Repository,
    *,
    client: AuthenticatedClient,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    skip: int | Unset = UNSET,
    search_key: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    sort_key: str | Unset = UNSET,
) -> Response[ActionResult | ListRevisionsResponse]:
    """Lists revision history.

     Returns the list of previous revisions to the repository. Supports optional start/end time and
    pagination.

    Args:
        universe_id (str):
        repository (Repository): Public API repository identifier. Only values exposed by the
            public API are included;
            internal repository types are not exposed to allow development and testing before
            enabling.

            InExperienceConfig

            RecommendationServicesConfig

            DataStoresConfig

            ExtendedServicesConfig

            LeaderboardsConfig

            ExperienceUserConfig

            JourneysConfig

            AntiCheatConfig

            DataCaptureConfig
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        max_page_size (int | Unset):
        skip (int | Unset):
        search_key (str | Unset):
        sort_order (str | Unset):
        sort_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActionResult | ListRevisionsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        repository=repository,
        start_time=start_time,
        end_time=end_time,
        max_page_size=max_page_size,
        skip=skip,
        search_key=search_key,
        sort_order=sort_order,
        sort_key=sort_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    repository: Repository,
    *,
    client: AuthenticatedClient,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    skip: int | Unset = UNSET,
    search_key: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    sort_key: str | Unset = UNSET,
) -> ActionResult | ListRevisionsResponse | None:
    """Lists revision history.

     Returns the list of previous revisions to the repository. Supports optional start/end time and
    pagination.

    Args:
        universe_id (str):
        repository (Repository): Public API repository identifier. Only values exposed by the
            public API are included;
            internal repository types are not exposed to allow development and testing before
            enabling.

            InExperienceConfig

            RecommendationServicesConfig

            DataStoresConfig

            ExtendedServicesConfig

            LeaderboardsConfig

            ExperienceUserConfig

            JourneysConfig

            AntiCheatConfig

            DataCaptureConfig
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        max_page_size (int | Unset):
        skip (int | Unset):
        search_key (str | Unset):
        sort_order (str | Unset):
        sort_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActionResult | ListRevisionsResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        repository=repository,
        client=client,
        start_time=start_time,
        end_time=end_time,
        max_page_size=max_page_size,
        skip=skip,
        search_key=search_key,
        sort_order=sort_order,
        sort_key=sort_key,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    repository: Repository,
    *,
    client: AuthenticatedClient,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    skip: int | Unset = UNSET,
    search_key: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    sort_key: str | Unset = UNSET,
) -> Response[ActionResult | ListRevisionsResponse]:
    """Lists revision history.

     Returns the list of previous revisions to the repository. Supports optional start/end time and
    pagination.

    Args:
        universe_id (str):
        repository (Repository): Public API repository identifier. Only values exposed by the
            public API are included;
            internal repository types are not exposed to allow development and testing before
            enabling.

            InExperienceConfig

            RecommendationServicesConfig

            DataStoresConfig

            ExtendedServicesConfig

            LeaderboardsConfig

            ExperienceUserConfig

            JourneysConfig

            AntiCheatConfig

            DataCaptureConfig
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        max_page_size (int | Unset):
        skip (int | Unset):
        search_key (str | Unset):
        sort_order (str | Unset):
        sort_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActionResult | ListRevisionsResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        repository=repository,
        start_time=start_time,
        end_time=end_time,
        max_page_size=max_page_size,
        skip=skip,
        search_key=search_key,
        sort_order=sort_order,
        sort_key=sort_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    repository: Repository,
    *,
    client: AuthenticatedClient,
    start_time: datetime.datetime | Unset = UNSET,
    end_time: datetime.datetime | Unset = UNSET,
    max_page_size: int | Unset = UNSET,
    skip: int | Unset = UNSET,
    search_key: str | Unset = UNSET,
    sort_order: str | Unset = UNSET,
    sort_key: str | Unset = UNSET,
) -> ActionResult | ListRevisionsResponse | None:
    """Lists revision history.

     Returns the list of previous revisions to the repository. Supports optional start/end time and
    pagination.

    Args:
        universe_id (str):
        repository (Repository): Public API repository identifier. Only values exposed by the
            public API are included;
            internal repository types are not exposed to allow development and testing before
            enabling.

            InExperienceConfig

            RecommendationServicesConfig

            DataStoresConfig

            ExtendedServicesConfig

            LeaderboardsConfig

            ExperienceUserConfig

            JourneysConfig

            AntiCheatConfig

            DataCaptureConfig
        start_time (datetime.datetime | Unset):
        end_time (datetime.datetime | Unset):
        max_page_size (int | Unset):
        skip (int | Unset):
        search_key (str | Unset):
        sort_order (str | Unset):
        sort_key (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActionResult | ListRevisionsResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            repository=repository,
            client=client,
            start_time=start_time,
            end_time=end_time,
            max_page_size=max_page_size,
            skip=skip,
            search_key=search_key,
            sort_order=sort_order,
            sort_key=sort_key,
        )
    ).parsed
