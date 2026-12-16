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
{'x-roblox-stability': 'STABLE', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 200}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 200}}, 'x-roblox-scopes': [{'name': 'universe.place.luau-execution-session:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}, {'name': 'universe.place.luau-execution-session:write', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Luau Execution'}
"""


from ...models.luau_execution_session_task import LuauExecutionSessionTask
from ...models.luau_execution_session_task_view import LuauExecutionSessionTaskView
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    place_id: int,
    version_id: int,
    luau_execution_session_id: str,
    task_id: str,
    *,
    view: LuauExecutionSessionTaskView | Unset = LuauExecutionSessionTaskView.BASIC,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_view: str | Unset = UNSET
    if not isinstance(view, Unset):
        json_view = view.value

    params["view"] = json_view

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/universes/{universe_id}/places/{place_id}/versions/{version_id}/luau-execution-sessions/{luau_execution_session_id}/tasks/{task_id}".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            version_id=quote(str(version_id), safe=""),
            luau_execution_session_id=quote(str(luau_execution_session_id), safe=""),
            task_id=quote(str(task_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | LuauExecutionSessionTask | None:
    if response.status_code == 200:
        response_200 = LuauExecutionSessionTask.from_dict(response.json())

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

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | LuauExecutionSessionTask]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: int,
    place_id: int,
    version_id: int,
    luau_execution_session_id: str,
    task_id: str,
    *,
    client: AuthenticatedClient,
    view: LuauExecutionSessionTaskView | Unset = LuauExecutionSessionTaskView.BASIC,
) -> Response[Any | LuauExecutionSessionTask]:
    """Get Luau Execution Session Task

     Gets information about a task.

    Args:
        universe_id (int):
        place_id (int):
        version_id (int):
        luau_execution_session_id (str):
        task_id (str):
        view (LuauExecutionSessionTaskView | Unset): View of a luau execution session task.

            BASIC

            FULL Default: LuauExecutionSessionTaskView.BASIC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LuauExecutionSessionTask]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        version_id=version_id,
        luau_execution_session_id=luau_execution_session_id,
        task_id=task_id,
        view=view,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    place_id: int,
    version_id: int,
    luau_execution_session_id: str,
    task_id: str,
    *,
    client: AuthenticatedClient,
    view: LuauExecutionSessionTaskView | Unset = LuauExecutionSessionTaskView.BASIC,
) -> Any | LuauExecutionSessionTask | None:
    """Get Luau Execution Session Task

     Gets information about a task.

    Args:
        universe_id (int):
        place_id (int):
        version_id (int):
        luau_execution_session_id (str):
        task_id (str):
        view (LuauExecutionSessionTaskView | Unset): View of a luau execution session task.

            BASIC

            FULL Default: LuauExecutionSessionTaskView.BASIC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LuauExecutionSessionTask
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        version_id=version_id,
        luau_execution_session_id=luau_execution_session_id,
        task_id=task_id,
        client=client,
        view=view,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    place_id: int,
    version_id: int,
    luau_execution_session_id: str,
    task_id: str,
    *,
    client: AuthenticatedClient,
    view: LuauExecutionSessionTaskView | Unset = LuauExecutionSessionTaskView.BASIC,
) -> Response[Any | LuauExecutionSessionTask]:
    """Get Luau Execution Session Task

     Gets information about a task.

    Args:
        universe_id (int):
        place_id (int):
        version_id (int):
        luau_execution_session_id (str):
        task_id (str):
        view (LuauExecutionSessionTaskView | Unset): View of a luau execution session task.

            BASIC

            FULL Default: LuauExecutionSessionTaskView.BASIC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | LuauExecutionSessionTask]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        version_id=version_id,
        luau_execution_session_id=luau_execution_session_id,
        task_id=task_id,
        view=view,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    place_id: int,
    version_id: int,
    luau_execution_session_id: str,
    task_id: str,
    *,
    client: AuthenticatedClient,
    view: LuauExecutionSessionTaskView | Unset = LuauExecutionSessionTaskView.BASIC,
) -> Any | LuauExecutionSessionTask | None:
    """Get Luau Execution Session Task

     Gets information about a task.

    Args:
        universe_id (int):
        place_id (int):
        version_id (int):
        luau_execution_session_id (str):
        task_id (str):
        view (LuauExecutionSessionTaskView | Unset): View of a luau execution session task.

            BASIC

            FULL Default: LuauExecutionSessionTaskView.BASIC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | LuauExecutionSessionTask
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            version_id=version_id,
            luau_execution_session_id=luau_execution_session_id,
            task_id=task_id,
            client=client,
            view=view,
        )
    ).parsed
