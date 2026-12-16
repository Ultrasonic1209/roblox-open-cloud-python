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
from ...models.creator_contact_type import CreatorContactType
from ...models.get_creator_contact_response import GetCreatorContactResponse


def _get_kwargs(
    *,
    creator_type: BrandPlatformApiCreatorType,
    creator_id: str,
    contact_type: CreatorContactType,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_creator_type = creator_type.value
    params["creatorType"] = json_creator_type

    params["creatorId"] = creator_id

    json_contact_type = contact_type.value
    params["contactType"] = json_contact_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/brand-platform/v1/brand-metadata/creator/contact-info",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> BrandPlatformApiErrorResponse | GetCreatorContactResponse | None:
    if response.status_code == 200:
        response_200 = GetCreatorContactResponse.from_dict(response.json())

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
) -> Response[BrandPlatformApiErrorResponse | GetCreatorContactResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    creator_type: BrandPlatformApiCreatorType,
    creator_id: str,
    contact_type: CreatorContactType,
) -> Response[BrandPlatformApiErrorResponse | GetCreatorContactResponse]:
    """Get creator contact information.

    Args:
        creator_type (BrandPlatformApiCreatorType):
        creator_id (str):
        contact_type (CreatorContactType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BrandPlatformApiErrorResponse | GetCreatorContactResponse]
    """

    kwargs = _get_kwargs(
        creator_type=creator_type,
        creator_id=creator_id,
        contact_type=contact_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    creator_type: BrandPlatformApiCreatorType,
    creator_id: str,
    contact_type: CreatorContactType,
) -> BrandPlatformApiErrorResponse | GetCreatorContactResponse | None:
    """Get creator contact information.

    Args:
        creator_type (BrandPlatformApiCreatorType):
        creator_id (str):
        contact_type (CreatorContactType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BrandPlatformApiErrorResponse | GetCreatorContactResponse
    """

    return sync_detailed(
        client=client,
        creator_type=creator_type,
        creator_id=creator_id,
        contact_type=contact_type,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    creator_type: BrandPlatformApiCreatorType,
    creator_id: str,
    contact_type: CreatorContactType,
) -> Response[BrandPlatformApiErrorResponse | GetCreatorContactResponse]:
    """Get creator contact information.

    Args:
        creator_type (BrandPlatformApiCreatorType):
        creator_id (str):
        contact_type (CreatorContactType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BrandPlatformApiErrorResponse | GetCreatorContactResponse]
    """

    kwargs = _get_kwargs(
        creator_type=creator_type,
        creator_id=creator_id,
        contact_type=contact_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    creator_type: BrandPlatformApiCreatorType,
    creator_id: str,
    contact_type: CreatorContactType,
) -> BrandPlatformApiErrorResponse | GetCreatorContactResponse | None:
    """Get creator contact information.

    Args:
        creator_type (BrandPlatformApiCreatorType):
        creator_id (str):
        contact_type (CreatorContactType):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BrandPlatformApiErrorResponse | GetCreatorContactResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            creator_type=creator_type,
            creator_id=creator_id,
            contact_type=contact_type,
        )
    ).parsed
