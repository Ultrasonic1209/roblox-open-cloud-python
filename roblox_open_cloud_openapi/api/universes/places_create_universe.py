from http import HTTPStatus
from typing import TYPE_CHECKING, Any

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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 300}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 300}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 300}, 'perIpOauth2Override': {'period': 'MINUTE', 'maxInPeriod': 300}}, 'x-roblox-scopes': [{'name': 'universe:write', 'targetResourceSpecifier': ''}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.create_universe_operation_request import CreateUniverseOperationRequest
from ...models.create_universe_operation_response import CreateUniverseOperationResponse
from ...types import Unset


def _get_kwargs(
    *,
    body: CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | Unset = UNSET,
    group_id: int | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["groupId"] = group_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/universes/v1/universes/create",
        "params": params,
    }

    if isinstance(body, CreateUniverseOperationRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CreateUniverseOperationRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateUniverseOperationRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CreateUniverseOperationRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CreateUniverseOperationResponse | None:
    if response.status_code == 200:
        response_200 = CreateUniverseOperationResponse.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CreateUniverseOperationResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | Unset = UNSET,
    group_id: int | Unset = UNSET,
) -> Response[CreateUniverseOperationResponse]:
    """Creates an experience from a template place, owned by the caller or by a group.

    Args:
        group_id (int | Unset):
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateUniverseOperationResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        group_id=group_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | Unset = UNSET,
    group_id: int | Unset = UNSET,
) -> CreateUniverseOperationResponse | None:
    """Creates an experience from a template place, owned by the caller or by a group.

    Args:
        group_id (int | Unset):
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateUniverseOperationResponse
    """

    return sync_detailed(
        client=client,
        body=body,
        group_id=group_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | Unset = UNSET,
    group_id: int | Unset = UNSET,
) -> Response[CreateUniverseOperationResponse]:
    """Creates an experience from a template place, owned by the caller or by a group.

    Args:
        group_id (int | Unset):
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateUniverseOperationResponse]
    """

    kwargs = _get_kwargs(
        body=body,
        group_id=group_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | CreateUniverseOperationRequest
    | Unset = UNSET,
    group_id: int | Unset = UNSET,
) -> CreateUniverseOperationResponse | None:
    """Creates an experience from a template place, owned by the caller or by a group.

    Args:
        group_id (int | Unset):
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation
        body (CreateUniverseOperationRequest | Unset): request for
            Roblox.UniversesApi.CreateUniverseOperation

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateUniverseOperationResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            group_id=group_id,
        )
    ).parsed
