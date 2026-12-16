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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 120}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 120}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 360}, 'perIpOauth2Override': {'period': 'MINUTE', 'maxInPeriod': 360}}, 'x-roblox-scopes': [{'name': 'business-account:read'}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


from ...models.brand_platform_api_creator_type import BrandPlatformApiCreatorType
from ...models.brand_platform_api_error_response import BrandPlatformApiErrorResponse
from ...models.get_creator_invoice_readiness_response import GetCreatorInvoiceReadinessResponse
from ...types import Unset


def _get_kwargs(
    *,
    creator_id: str | Unset = UNSET,
    creator_type: BrandPlatformApiCreatorType | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["CreatorId"] = creator_id

    json_creator_type: str | Unset = UNSET
    if not isinstance(creator_type, Unset):
        json_creator_type = creator_type.value

    params["CreatorType"] = json_creator_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/brand-platform/v1/brand-metadata/creator/invoice-readiness",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse | None:
    if response.status_code == 200:
        response_200 = GetCreatorInvoiceReadinessResponse.from_dict(response.json())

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
) -> Response[BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    creator_id: str | Unset = UNSET,
    creator_type: BrandPlatformApiCreatorType | Unset = UNSET,
) -> Response[BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse]:
    """Get creator invoice readiness without returning account or contact details.

    Args:
        creator_id (str | Unset):
        creator_type (BrandPlatformApiCreatorType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse]
    """

    kwargs = _get_kwargs(
        creator_id=creator_id,
        creator_type=creator_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    creator_id: str | Unset = UNSET,
    creator_type: BrandPlatformApiCreatorType | Unset = UNSET,
) -> BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse | None:
    """Get creator invoice readiness without returning account or contact details.

    Args:
        creator_id (str | Unset):
        creator_type (BrandPlatformApiCreatorType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse
    """

    return sync_detailed(
        client=client,
        creator_id=creator_id,
        creator_type=creator_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    creator_id: str | Unset = UNSET,
    creator_type: BrandPlatformApiCreatorType | Unset = UNSET,
) -> Response[BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse]:
    """Get creator invoice readiness without returning account or contact details.

    Args:
        creator_id (str | Unset):
        creator_type (BrandPlatformApiCreatorType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse]
    """

    kwargs = _get_kwargs(
        creator_id=creator_id,
        creator_type=creator_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    creator_id: str | Unset = UNSET,
    creator_type: BrandPlatformApiCreatorType | Unset = UNSET,
) -> BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse | None:
    """Get creator invoice readiness without returning account or contact details.

    Args:
        creator_id (str | Unset):
        creator_type (BrandPlatformApiCreatorType | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BrandPlatformApiErrorResponse | GetCreatorInvoiceReadinessResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            creator_id=creator_id,
            creator_type=creator_type,
        )
    ).parsed
