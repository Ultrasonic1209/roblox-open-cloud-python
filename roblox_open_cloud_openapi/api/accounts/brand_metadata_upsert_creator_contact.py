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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'DAY', 'maxInPeriod': 120}, 'perOauth2Authorization': {'period': 'DAY', 'maxInPeriod': 120}, 'perIpApiKeyOverride': {'period': 'DAY', 'maxInPeriod': 360}, 'perIpOauth2Override': {'period': 'DAY', 'maxInPeriod': 360}}, 'x-roblox-scopes': [{'name': 'business-account:write'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


from ...models.brand_platform_api_error_response import BrandPlatformApiErrorResponse
from ...models.upsert_creator_contact_request import UpsertCreatorContactRequest
from ...models.upsert_creator_contact_response import UpsertCreatorContactResponse


def _get_kwargs(
    *,
    body: UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/brand-platform/v1/brand-metadata/creator/contact-info",
    }

    if isinstance(body, UpsertCreatorContactRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, UpsertCreatorContactRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, UpsertCreatorContactRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, UpsertCreatorContactRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BrandPlatformApiErrorResponse | UpsertCreatorContactResponse | None:
    if response.status_code == 200:
        response_200 = UpsertCreatorContactResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = BrandPlatformApiErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = BrandPlatformApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = BrandPlatformApiErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = BrandPlatformApiErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = BrandPlatformApiErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = BrandPlatformApiErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[BrandPlatformApiErrorResponse | UpsertCreatorContactResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | Unset = UNSET,
) -> Response[BrandPlatformApiErrorResponse | UpsertCreatorContactResponse]:
    """Upsert creator contact information.

    Args:
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BrandPlatformApiErrorResponse | UpsertCreatorContactResponse]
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
    body: UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | Unset = UNSET,
) -> BrandPlatformApiErrorResponse | UpsertCreatorContactResponse | None:
    """Upsert creator contact information.

    Args:
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BrandPlatformApiErrorResponse | UpsertCreatorContactResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | Unset = UNSET,
) -> Response[BrandPlatformApiErrorResponse | UpsertCreatorContactResponse]:
    """Upsert creator contact information.

    Args:
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BrandPlatformApiErrorResponse | UpsertCreatorContactResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | UpsertCreatorContactRequest
    | Unset = UNSET,
) -> BrandPlatformApiErrorResponse | UpsertCreatorContactResponse | None:
    """Upsert creator contact information.

    Args:
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):
        body (UpsertCreatorContactRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BrandPlatformApiErrorResponse | UpsertCreatorContactResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
