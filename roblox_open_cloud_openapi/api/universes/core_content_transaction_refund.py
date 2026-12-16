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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'universe.fee-deposit:write', 'targetResourceSpecifier': 'transaction', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Universes'}
"""


from ...models.core_content_transaction_api_error_response import CoreContentTransactionApiErrorResponse
from ...models.transaction_variant_enum import TransactionVariantEnum
from ...types import Unset


def _get_kwargs(
    universe_id: int,
    *,
    variant: TransactionVariantEnum | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_variant: str | Unset = UNSET
    if not isinstance(variant, Unset):
        json_variant = variant.value

    params["variant"] = json_variant

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/core-content/v1/transaction/{universe_id}/refund".format(
            universe_id=quote(str(universe_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | CoreContentTransactionApiErrorResponse | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

    if response.status_code == 401:
        response_401 = CoreContentTransactionApiErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = CoreContentTransactionApiErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = CoreContentTransactionApiErrorResponse.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | CoreContentTransactionApiErrorResponse]:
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
    variant: TransactionVariantEnum | Unset = UNSET,
) -> Response[Any | CoreContentTransactionApiErrorResponse]:
    """Refunds the acting creator's current Pending/Charged transaction for the given universe.

    Args:
        universe_id (int):
        variant (TransactionVariantEnum | Unset): Type of Select transaction.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CoreContentTransactionApiErrorResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        variant=variant,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    variant: TransactionVariantEnum | Unset = UNSET,
) -> Any | CoreContentTransactionApiErrorResponse | None:
    """Refunds the acting creator's current Pending/Charged transaction for the given universe.

    Args:
        universe_id (int):
        variant (TransactionVariantEnum | Unset): Type of Select transaction.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CoreContentTransactionApiErrorResponse
    """

    return sync_detailed(
        universe_id=universe_id,
        client=client,
        variant=variant,
    ).parsed


async def asyncio_detailed(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    variant: TransactionVariantEnum | Unset = UNSET,
) -> Response[Any | CoreContentTransactionApiErrorResponse]:
    """Refunds the acting creator's current Pending/Charged transaction for the given universe.

    Args:
        universe_id (int):
        variant (TransactionVariantEnum | Unset): Type of Select transaction.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | CoreContentTransactionApiErrorResponse]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        variant=variant,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: int,
    *,
    client: AuthenticatedClient,
    variant: TransactionVariantEnum | Unset = UNSET,
) -> Any | CoreContentTransactionApiErrorResponse | None:
    """Refunds the acting creator's current Pending/Charged transaction for the given universe.

    Args:
        universe_id (int):
        variant (TransactionVariantEnum | Unset): Type of Select transaction.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | CoreContentTransactionApiErrorResponse
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            client=client,
            variant=variant,
        )
    ).parsed
