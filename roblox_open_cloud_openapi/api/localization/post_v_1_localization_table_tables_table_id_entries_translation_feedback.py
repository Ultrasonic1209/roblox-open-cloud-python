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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.localization:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Localization'}
"""


from uuid import UUID

from ...models.roblox_localization_tables_api_get_table_entries_translation_feedback_request import (
    RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest,
)
from ...models.roblox_localization_tables_api_get_table_entries_translation_feedback_response import (
    RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse,
)
from ...types import Unset


def _get_kwargs(
    table_id: UUID,
    *,
    body: RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | Unset = UNSET,
    game_id: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["gameId"] = game_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://localizationtables.roblox.com/v1/localization-table/tables/{table_id}/entries/translation-feedback".format(
            table_id=quote(str(table_id), safe=""),
        ),
        "params": params,
    }

    if isinstance(body, RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse | None:
    if response.status_code == 200:
        response_200 = RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse.from_dict(response.json())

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

    if response.status_code == 429:
        response_429 = cast(Any, None)
        return response_429

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    table_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | Unset = UNSET,
    game_id: int | Unset = UNSET,
) -> Response[Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse]:
    """Gets the translation feedback for each entry passed in.

    Args:
        table_id (UUID):
        game_id (int | Unset):
        body (RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest): A request
            model for GetTableEntriesTranslationFeedback.
        body (RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest): A request
            model for GetTableEntriesTranslationFeedback.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse]
    """

    kwargs = _get_kwargs(
        table_id=table_id,
        body=body,
        game_id=game_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    table_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | Unset = UNSET,
    game_id: int | Unset = UNSET,
) -> Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse | None:
    """Gets the translation feedback for each entry passed in.

    Args:
        table_id (UUID):
        game_id (int | Unset):
        body (RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest): A request
            model for GetTableEntriesTranslationFeedback.
        body (RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest): A request
            model for GetTableEntriesTranslationFeedback.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse
    """

    return sync_detailed(
        table_id=table_id,
        client=client,
        body=body,
        game_id=game_id,
    ).parsed


async def asyncio_detailed(
    table_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | Unset = UNSET,
    game_id: int | Unset = UNSET,
) -> Response[Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse]:
    """Gets the translation feedback for each entry passed in.

    Args:
        table_id (UUID):
        game_id (int | Unset):
        body (RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest): A request
            model for GetTableEntriesTranslationFeedback.
        body (RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest): A request
            model for GetTableEntriesTranslationFeedback.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse]
    """

    kwargs = _get_kwargs(
        table_id=table_id,
        body=body,
        game_id=game_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    table_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest
    | Unset = UNSET,
    game_id: int | Unset = UNSET,
) -> Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse | None:
    """Gets the translation feedback for each entry passed in.

    Args:
        table_id (UUID):
        game_id (int | Unset):
        body (RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest): A request
            model for GetTableEntriesTranslationFeedback.
        body (RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackRequest): A request
            model for GetTableEntriesTranslationFeedback.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxLocalizationTablesApiGetTableEntriesTranslationFeedbackResponse
    """

    return (
        await asyncio_detailed(
            table_id=table_id,
            client=client,
            body=body,
            game_id=game_id,
        )
    ).parsed
