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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 60}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 60}}, 'x-roblox-scopes': [{'name': 'marketplace.item:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Assets'}
"""


from ...models.roblox_catalog_api_topic_request_model import RobloxCatalogApiTopicRequestModel
from ...models.roblox_catalog_api_topic_response import RobloxCatalogApiTopicResponse


def _get_kwargs(
    *,
    body: RobloxCatalogApiTopicRequestModel | RobloxCatalogApiTopicRequestModel | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://catalog.roblox.com/v1/topic/get-topics",
    }

    if isinstance(body, RobloxCatalogApiTopicRequestModel):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxCatalogApiTopicRequestModel):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxCatalogApiTopicResponse | None:
    if response.status_code == 200:
        response_200 = RobloxCatalogApiTopicResponse.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = cast(Any, None)
        return response_403

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxCatalogApiTopicResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxCatalogApiTopicRequestModel | RobloxCatalogApiTopicRequestModel | Unset = UNSET,
) -> Response[Any | RobloxCatalogApiTopicResponse]:
    """Gets topics for a populated request, or trending queries when the request has no topic inputs.
    Topics and queries are mutually exclusive in the response.

    Args:
        body (RobloxCatalogApiTopicRequestModel):
        body (RobloxCatalogApiTopicRequestModel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxCatalogApiTopicResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: RobloxCatalogApiTopicRequestModel | RobloxCatalogApiTopicRequestModel | Unset = UNSET,
) -> Any | RobloxCatalogApiTopicResponse | None:
    """Gets topics for a populated request, or trending queries when the request has no topic inputs.
    Topics and queries are mutually exclusive in the response.

    Args:
        body (RobloxCatalogApiTopicRequestModel):
        body (RobloxCatalogApiTopicRequestModel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxCatalogApiTopicResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxCatalogApiTopicRequestModel | RobloxCatalogApiTopicRequestModel | Unset = UNSET,
) -> Response[Any | RobloxCatalogApiTopicResponse]:
    """Gets topics for a populated request, or trending queries when the request has no topic inputs.
    Topics and queries are mutually exclusive in the response.

    Args:
        body (RobloxCatalogApiTopicRequestModel):
        body (RobloxCatalogApiTopicRequestModel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxCatalogApiTopicResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RobloxCatalogApiTopicRequestModel | RobloxCatalogApiTopicRequestModel | Unset = UNSET,
) -> Any | RobloxCatalogApiTopicResponse | None:
    """Gets topics for a populated request, or trending queries when the request has no topic inputs.
    Topics and queries are mutually exclusive in the response.

    Args:
        body (RobloxCatalogApiTopicRequestModel):
        body (RobloxCatalogApiTopicRequestModel):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxCatalogApiTopicResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
