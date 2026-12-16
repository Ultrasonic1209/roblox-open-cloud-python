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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts', 'x-roblox-recommended-alternatives': [{'url': 'https://users.roblox.com/v1/description', 'httpMethod': 'POST', 'documentationUrl': 'https://create.roblox.com/docs/cloud/reference/features/accounts#users_post_v1_description'}]}
"""

import sys

if sys.version_info >= (3, 13):
    from warnings import deprecated
else:
    from typing_extensions import deprecated

from ...models.roblox_account_information_api_models_description_request import (
    RobloxAccountInformationApiModelsDescriptionRequest,
)
from ...models.roblox_account_information_api_models_description_response import (
    RobloxAccountInformationApiModelsDescriptionResponse,
)


def _get_kwargs(
    *,
    body: RobloxAccountInformationApiModelsDescriptionRequest
    | RobloxAccountInformationApiModelsDescriptionRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://accountinformation.roblox.com/v1/description",
    }

    if isinstance(body, RobloxAccountInformationApiModelsDescriptionRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxAccountInformationApiModelsDescriptionRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxAccountInformationApiModelsDescriptionResponse | None:
    if response.status_code == 200:
        response_200 = RobloxAccountInformationApiModelsDescriptionResponse.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = cast(Any, None)
        return response_500

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxAccountInformationApiModelsDescriptionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/accounts#accountinformation_post_v1_description"
)
def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxAccountInformationApiModelsDescriptionRequest
    | RobloxAccountInformationApiModelsDescriptionRequest
    | Unset = UNSET,
) -> Response[Any | RobloxAccountInformationApiModelsDescriptionResponse]:
    """Update the user's description

     Replaced by users.roblox.com/v1/description

    Args:
        body (RobloxAccountInformationApiModelsDescriptionRequest): The description request
        body (RobloxAccountInformationApiModelsDescriptionRequest): The description request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxAccountInformationApiModelsDescriptionResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/accounts#accountinformation_post_v1_description"
)
def sync(
    *,
    client: AuthenticatedClient,
    body: RobloxAccountInformationApiModelsDescriptionRequest
    | RobloxAccountInformationApiModelsDescriptionRequest
    | Unset = UNSET,
) -> Any | RobloxAccountInformationApiModelsDescriptionResponse | None:
    """Update the user's description

     Replaced by users.roblox.com/v1/description

    Args:
        body (RobloxAccountInformationApiModelsDescriptionRequest): The description request
        body (RobloxAccountInformationApiModelsDescriptionRequest): The description request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxAccountInformationApiModelsDescriptionResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/accounts#accountinformation_post_v1_description"
)
async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: RobloxAccountInformationApiModelsDescriptionRequest
    | RobloxAccountInformationApiModelsDescriptionRequest
    | Unset = UNSET,
) -> Response[Any | RobloxAccountInformationApiModelsDescriptionResponse]:
    """Update the user's description

     Replaced by users.roblox.com/v1/description

    Args:
        body (RobloxAccountInformationApiModelsDescriptionRequest): The description request
        body (RobloxAccountInformationApiModelsDescriptionRequest): The description request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxAccountInformationApiModelsDescriptionResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


@deprecated(
    "Roblox has deprecated this endpoint. See documentation: https://create.roblox.com/docs/cloud/reference/features/accounts#accountinformation_post_v1_description"
)
async def asyncio(
    *,
    client: AuthenticatedClient,
    body: RobloxAccountInformationApiModelsDescriptionRequest
    | RobloxAccountInformationApiModelsDescriptionRequest
    | Unset = UNSET,
) -> Any | RobloxAccountInformationApiModelsDescriptionResponse | None:
    """Update the user's description

     Replaced by users.roblox.com/v1/description

    Args:
        body (RobloxAccountInformationApiModelsDescriptionRequest): The description request
        body (RobloxAccountInformationApiModelsDescriptionRequest): The description request

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxAccountInformationApiModelsDescriptionResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
