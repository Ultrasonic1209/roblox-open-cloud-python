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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 100}}, 'x-roblox-scopes': [{'name': 'extended-services:read', 'targetResourceSpecifier': '', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


from ...models.billing_activities_response import BillingActivitiesResponse


def _get_kwargs(
    group_id: int,
    *,
    start_year: int,
    start_month: int,
    end_year: int,
    end_month: int,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["startYear"] = start_year

    params["startMonth"] = start_month

    params["endYear"] = end_year

    params["endMonth"] = end_month

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/service-efficiency-api/v1/billing_activities/groups/{group_id}".format(
            group_id=quote(str(group_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | BillingActivitiesResponse | None:
    if response.status_code == 200:
        response_200 = BillingActivitiesResponse.from_dict(response.json())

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
) -> Response[Any | BillingActivitiesResponse]:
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
    start_year: int,
    start_month: int,
    end_year: int,
    end_month: int,
) -> Response[Any | BillingActivitiesResponse]:
    """Operation to Get Billing Activities

    Args:
        group_id (int):
        start_year (int):
        start_month (int):
        end_year (int):
        end_month (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BillingActivitiesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        start_year=start_year,
        start_month=start_month,
        end_year=end_year,
        end_month=end_month,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    group_id: int,
    *,
    client: AuthenticatedClient,
    start_year: int,
    start_month: int,
    end_year: int,
    end_month: int,
) -> Any | BillingActivitiesResponse | None:
    """Operation to Get Billing Activities

    Args:
        group_id (int):
        start_year (int):
        start_month (int):
        end_year (int):
        end_month (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BillingActivitiesResponse
    """

    return sync_detailed(
        group_id=group_id,
        client=client,
        start_year=start_year,
        start_month=start_month,
        end_year=end_year,
        end_month=end_month,
    ).parsed


async def asyncio_detailed(
    group_id: int,
    *,
    client: AuthenticatedClient,
    start_year: int,
    start_month: int,
    end_year: int,
    end_month: int,
) -> Response[Any | BillingActivitiesResponse]:
    """Operation to Get Billing Activities

    Args:
        group_id (int):
        start_year (int):
        start_month (int):
        end_year (int):
        end_month (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | BillingActivitiesResponse]
    """

    kwargs = _get_kwargs(
        group_id=group_id,
        start_year=start_year,
        start_month=start_month,
        end_year=end_year,
        end_month=end_month,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    group_id: int,
    *,
    client: AuthenticatedClient,
    start_year: int,
    start_month: int,
    end_year: int,
    end_month: int,
) -> Any | BillingActivitiesResponse | None:
    """Operation to Get Billing Activities

    Args:
        group_id (int):
        start_year (int):
        start_month (int):
        end_year (int):
        end_month (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | BillingActivitiesResponse
    """

    return (
        await asyncio_detailed(
            group_id=group_id,
            client=client,
            start_year=start_year,
            start_month=start_month,
            end_year=end_year,
            end_month=end_month,
        )
    ).parsed
