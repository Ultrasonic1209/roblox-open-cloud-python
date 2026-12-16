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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1200}}, 'x-roblox-scopes': [{'name': 'studio.beta-feature:write', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Studio'}
"""


from ...models.create_or_update_beta_feature_metadata_request import CreateOrUpdateBetaFeatureMetadataRequest
from ...types import Unset


def _get_kwargs(
    *,
    body: CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/studio-user-data-api/beta-feature-metadata",
    }

    if isinstance(body, CreateOrUpdateBetaFeatureMetadataRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json-patch+json"
    if isinstance(body, CreateOrUpdateBetaFeatureMetadataRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, CreateOrUpdateBetaFeatureMetadataRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"
    if isinstance(body, CreateOrUpdateBetaFeatureMetadataRequest):
        if not isinstance(body, Unset):
            _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/*+json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 200:
        return None

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | Unset = UNSET,
) -> Response[Any]:
    """Adds BetaFeature Metadata to database.

     Updates associated beta feature metadata.

    Args:
        body (CreateOrUpdateBetaFeatureMetadataRequest | Unset): Request model for Create or
            Update Beta Features Metadata endpoint
        body (CreateOrUpdateBetaFeatureMetadataRequest | Unset): Request model for Create or
            Update Beta Features Metadata endpoint
        body (CreateOrUpdateBetaFeatureMetadataRequest | Unset): Request model for Create or
            Update Beta Features Metadata endpoint
        body (CreateOrUpdateBetaFeatureMetadataRequest | Unset): Request model for Create or
            Update Beta Features Metadata endpoint

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | CreateOrUpdateBetaFeatureMetadataRequest
    | Unset = UNSET,
) -> Response[Any]:
    """Adds BetaFeature Metadata to database.

     Updates associated beta feature metadata.

    Args:
        body (CreateOrUpdateBetaFeatureMetadataRequest | Unset): Request model for Create or
            Update Beta Features Metadata endpoint
        body (CreateOrUpdateBetaFeatureMetadataRequest | Unset): Request model for Create or
            Update Beta Features Metadata endpoint
        body (CreateOrUpdateBetaFeatureMetadataRequest | Unset): Request model for Create or
            Update Beta Features Metadata endpoint
        body (CreateOrUpdateBetaFeatureMetadataRequest | Unset): Request model for Create or
            Update Beta Features Metadata endpoint

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
