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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 50}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 50}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-scopes': [{'name': 'universe:read', 'targetResourceSpecifier': 'universes'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Observability'}
"""


from ...models.action_result import ActionResult
from ...models.play_session_query_request import PlaySessionQueryRequest
from ...models.play_session_query_response import PlaySessionQueryResponse


def _get_kwargs(
    universe_id: int,
    *,
    body: PlaySessionQueryRequest | PlaySessionQueryRequest | PlaySessionQueryRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/universe-session-metadata-service/v1/universes/{universe_id}/play-sessions/query".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
    }

    if isinstance(body, PlaySessionQueryRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, PlaySessionQueryRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, PlaySessionQueryRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ActionResult | PlaySessionQueryResponse | None:
    if response.status_code == 200:
        response_200 = PlaySessionQueryResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ActionResult.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ActionResult.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ActionResult.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = ActionResult.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ActionResult | PlaySessionQueryResponse]:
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
    body: PlaySessionQueryRequest | PlaySessionQueryRequest | PlaySessionQueryRequest | Unset = UNSET,
) -> Response[ActionResult | PlaySessionQueryResponse]:
    """Returns the play sessions of a universe that match the supplied filters, most recently started
    first.

     Returns at most 500 sessions. There is no paging. `totalCount` is how many sessions
    match the filters. It is exact up to 10,000, and 10,000 means there are at least 10,000
    matches. Narrow `startTime` and `endTime` to see older sessions. The response
    does not include the player.

    The universe comes from the path. Every filter in the body is optional. Filters are combined
    with AND. A filter that lists several values matches a session that has any one of them.
    Each list can contain at most 100 values. `playSessionIds` and
    `customEventNames` cannot contain blank values. `funnelName` cannot be blank.

    `startTime` and `endTime` bound session start time, inclusively. `endTime`
    defaults to the current time. `startTime` defaults to 31 days before `endTime`,
    but not earlier than 31 days before now. The window cannot be longer than 31 days, an
    explicit `startTime` cannot be in the future or older than 31 days, and
    `startTime` must be before `endTime`.

    `playSessionIds` must be hyphenated GUIDs. `placeIds` must be positive numbers, or
    `-1` for a place created while the experience is running. `placeVersions` must be
    zero or positive numbers. Version `0` is the version recorded for that in-game place.
    A numeric range is inclusive, either bound may be omitted, and bounds
    cannot be negative. For `durationMilliseconds`, `min` must be greater than zero
    and `max` must be greater than `min`. A session that is still running matches
    `durationMilliseconds` on how long it has been running so far.

    A `universeId` of 0 or less, a missing body, or a filter that breaks these rules returns
    400. A request with no authenticated user returns 401. A user who cannot edit the universe
    returns 403.

    Args:
        universe_id (int):
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActionResult | PlaySessionQueryResponse]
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
    body: PlaySessionQueryRequest | PlaySessionQueryRequest | PlaySessionQueryRequest | Unset = UNSET,
) -> ActionResult | PlaySessionQueryResponse | None:
    """Returns the play sessions of a universe that match the supplied filters, most recently started
    first.

     Returns at most 500 sessions. There is no paging. `totalCount` is how many sessions
    match the filters. It is exact up to 10,000, and 10,000 means there are at least 10,000
    matches. Narrow `startTime` and `endTime` to see older sessions. The response
    does not include the player.

    The universe comes from the path. Every filter in the body is optional. Filters are combined
    with AND. A filter that lists several values matches a session that has any one of them.
    Each list can contain at most 100 values. `playSessionIds` and
    `customEventNames` cannot contain blank values. `funnelName` cannot be blank.

    `startTime` and `endTime` bound session start time, inclusively. `endTime`
    defaults to the current time. `startTime` defaults to 31 days before `endTime`,
    but not earlier than 31 days before now. The window cannot be longer than 31 days, an
    explicit `startTime` cannot be in the future or older than 31 days, and
    `startTime` must be before `endTime`.

    `playSessionIds` must be hyphenated GUIDs. `placeIds` must be positive numbers, or
    `-1` for a place created while the experience is running. `placeVersions` must be
    zero or positive numbers. Version `0` is the version recorded for that in-game place.
    A numeric range is inclusive, either bound may be omitted, and bounds
    cannot be negative. For `durationMilliseconds`, `min` must be greater than zero
    and `max` must be greater than `min`. A session that is still running matches
    `durationMilliseconds` on how long it has been running so far.

    A `universeId` of 0 or less, a missing body, or a filter that breaks these rules returns
    400. A request with no authenticated user returns 401. A user who cannot edit the universe
    returns 403.

    Args:
        universe_id (int):
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActionResult | PlaySessionQueryResponse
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
    body: PlaySessionQueryRequest | PlaySessionQueryRequest | PlaySessionQueryRequest | Unset = UNSET,
) -> Response[ActionResult | PlaySessionQueryResponse]:
    """Returns the play sessions of a universe that match the supplied filters, most recently started
    first.

     Returns at most 500 sessions. There is no paging. `totalCount` is how many sessions
    match the filters. It is exact up to 10,000, and 10,000 means there are at least 10,000
    matches. Narrow `startTime` and `endTime` to see older sessions. The response
    does not include the player.

    The universe comes from the path. Every filter in the body is optional. Filters are combined
    with AND. A filter that lists several values matches a session that has any one of them.
    Each list can contain at most 100 values. `playSessionIds` and
    `customEventNames` cannot contain blank values. `funnelName` cannot be blank.

    `startTime` and `endTime` bound session start time, inclusively. `endTime`
    defaults to the current time. `startTime` defaults to 31 days before `endTime`,
    but not earlier than 31 days before now. The window cannot be longer than 31 days, an
    explicit `startTime` cannot be in the future or older than 31 days, and
    `startTime` must be before `endTime`.

    `playSessionIds` must be hyphenated GUIDs. `placeIds` must be positive numbers, or
    `-1` for a place created while the experience is running. `placeVersions` must be
    zero or positive numbers. Version `0` is the version recorded for that in-game place.
    A numeric range is inclusive, either bound may be omitted, and bounds
    cannot be negative. For `durationMilliseconds`, `min` must be greater than zero
    and `max` must be greater than `min`. A session that is still running matches
    `durationMilliseconds` on how long it has been running so far.

    A `universeId` of 0 or less, a missing body, or a filter that breaks these rules returns
    400. A request with no authenticated user returns 401. A user who cannot edit the universe
    returns 403.

    Args:
        universe_id (int):
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActionResult | PlaySessionQueryResponse]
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
    body: PlaySessionQueryRequest | PlaySessionQueryRequest | PlaySessionQueryRequest | Unset = UNSET,
) -> ActionResult | PlaySessionQueryResponse | None:
    """Returns the play sessions of a universe that match the supplied filters, most recently started
    first.

     Returns at most 500 sessions. There is no paging. `totalCount` is how many sessions
    match the filters. It is exact up to 10,000, and 10,000 means there are at least 10,000
    matches. Narrow `startTime` and `endTime` to see older sessions. The response
    does not include the player.

    The universe comes from the path. Every filter in the body is optional. Filters are combined
    with AND. A filter that lists several values matches a session that has any one of them.
    Each list can contain at most 100 values. `playSessionIds` and
    `customEventNames` cannot contain blank values. `funnelName` cannot be blank.

    `startTime` and `endTime` bound session start time, inclusively. `endTime`
    defaults to the current time. `startTime` defaults to 31 days before `endTime`,
    but not earlier than 31 days before now. The window cannot be longer than 31 days, an
    explicit `startTime` cannot be in the future or older than 31 days, and
    `startTime` must be before `endTime`.

    `playSessionIds` must be hyphenated GUIDs. `placeIds` must be positive numbers, or
    `-1` for a place created while the experience is running. `placeVersions` must be
    zero or positive numbers. Version `0` is the version recorded for that in-game place.
    A numeric range is inclusive, either bound may be omitted, and bounds
    cannot be negative. For `durationMilliseconds`, `min` must be greater than zero
    and `max` must be greater than `min`. A session that is still running matches
    `durationMilliseconds` on how long it has been running so far.

    A `universeId` of 0 or less, a missing body, or a filter that breaks these rules returns
    400. A request with no authenticated user returns 401. A user who cannot edit the universe
    returns 403.

    Args:
        universe_id (int):
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.
        body (PlaySessionQueryRequest): Filters applied when listing the play sessions of a
            universe. The universe comes from the
            route, not from this body. Every filter is optional. A filter that lists several values
            matches
            a session that has any one of them, and all filters are combined with AND.

            There is no paging. A query returns at most 500 of the most recently started matching
            sessions.
            `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
            Narrow the time window to see older ones.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActionResult | PlaySessionQueryResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            body=body,
        )
    ).parsed
