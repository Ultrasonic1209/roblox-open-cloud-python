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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}, 'perIpApiKeyOverride': {'period': 'SECOND', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'extended-services:write', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


from ...models.set_service_efficiency_payment_method_response import SetServiceEfficiencyPaymentMethodResponse


def _get_kwargs(
    group_id: int,
    *,
    payment_profile_id: str,
    payment_profile_owner_type: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["paymentProfileId"] = payment_profile_id

    params["paymentProfileOwnerType"] = payment_profile_owner_type

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/service-efficiency-api/v1/payment_profiles/groups/{group_id}/service_efficiency".format(
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | SetServiceEfficiencyPaymentMethodResponse | None:
    if response.status_code == 200:
        response_200 = SetServiceEfficiencyPaymentMethodResponse.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404

    if response.status_code == 412:
        response_412 = cast(Any, None)
        return response_412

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
) -> Response[Any | SetServiceEfficiencyPaymentMethodResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    payment_profile_id: str,
    payment_profile_owner_type: str,
) -> Response[Any | SetServiceEfficiencyPaymentMethodResponse]:
    """Operation to Set the Service Efficiency Payment Method for a Group.

    Args:
        group_id (int):
        payment_profile_id (str):
        payment_profile_owner_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SetServiceEfficiencyPaymentMethodResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        payment_profile_id=payment_profile_id,
        payment_profile_owner_type=payment_profile_owner_type,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    *,
    client: AuthenticatedClient,
    payment_profile_id: str,
    payment_profile_owner_type: str,
) -> Any | SetServiceEfficiencyPaymentMethodResponse | None:
    """Operation to Set the Service Efficiency Payment Method for a Group.

    Args:
        group_id (int):
        payment_profile_id (str):
        payment_profile_owner_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SetServiceEfficiencyPaymentMethodResponse
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        payment_profile_id=payment_profile_id,
        payment_profile_owner_type=payment_profile_owner_type,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    payment_profile_id: str,
    payment_profile_owner_type: str,
) -> Response[Any | SetServiceEfficiencyPaymentMethodResponse]:
    """Operation to Set the Service Efficiency Payment Method for a Group.

    Args:
        group_id (int):
        payment_profile_id (str):
        payment_profile_owner_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | SetServiceEfficiencyPaymentMethodResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        payment_profile_id=payment_profile_id,
        payment_profile_owner_type=payment_profile_owner_type,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    payment_profile_id: str,
    payment_profile_owner_type: str,
) -> Any | SetServiceEfficiencyPaymentMethodResponse | None:
    """Operation to Set the Service Efficiency Payment Method for a Group.

    Args:
        group_id (int):
        payment_profile_id (str):
        payment_profile_owner_type (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | SetServiceEfficiencyPaymentMethodResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            payment_profile_id=payment_profile_id,
            payment_profile_owner_type=payment_profile_owner_type,
        )
    ).parsed
