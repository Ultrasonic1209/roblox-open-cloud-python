from http import HTTPStatus
from typing import TYPE_CHECKING, Any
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


from ...client import AuthenticatedClient, Client
from ...types import Response

"""
{'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 45}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Places'}
"""


from ...models.dmaas_operation import DmaasOperation
from ...models.status import Status


def _get_kwargs(
    universe_id: str,
    place_id: str,
    instance_id: str,
    operation_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id}/operations/{operation_id}".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            instance_id=quote(str(instance_id), safe=""),
            operation_id=quote(str(operation_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> DmaasOperation | Status:
    if response.status_code == 200:
        response_200 = DmaasOperation.from_dict(response.json())

        return response_200

    response_default = Status.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DmaasOperation | Status]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    universe_id: str,
    place_id: str,
    instance_id: str,
    operation_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DmaasOperation | Status]:
    """Get Update Instance Operation

     Retrieves the status of the operation to [update an
    instance](https://create.roblox.com/docs/cloud/reference/features/universes#Cloud_UpdateInstance).

    Args:
        universe_id (str):
        place_id (str):
        instance_id (str):
        operation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasOperation | Status]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        instance_id=instance_id,
        operation_id=operation_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    place_id: str,
    instance_id: str,
    operation_id: str,
    *,
    client: AuthenticatedClient,
) -> DmaasOperation | Status | None:
    """Get Update Instance Operation

     Retrieves the status of the operation to [update an
    instance](https://create.roblox.com/docs/cloud/reference/features/universes#Cloud_UpdateInstance).

    Args:
        universe_id (str):
        place_id (str):
        instance_id (str):
        operation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasOperation | Status
    """

    return sync_detailed(
        universe_id=universe_id,
        place_id=place_id,
        instance_id=instance_id,
        operation_id=operation_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    place_id: str,
    instance_id: str,
    operation_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DmaasOperation | Status]:
    """Get Update Instance Operation

     Retrieves the status of the operation to [update an
    instance](https://create.roblox.com/docs/cloud/reference/features/universes#Cloud_UpdateInstance).

    Args:
        universe_id (str):
        place_id (str):
        instance_id (str):
        operation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DmaasOperation | Status]
    """

    kwargs = _get_kwargs(
        universe_id=universe_id,
        place_id=place_id,
        instance_id=instance_id,
        operation_id=operation_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    place_id: str,
    instance_id: str,
    operation_id: str,
    *,
    client: AuthenticatedClient,
) -> DmaasOperation | Status | None:
    """Get Update Instance Operation

     Retrieves the status of the operation to [update an
    instance](https://create.roblox.com/docs/cloud/reference/features/universes#Cloud_UpdateInstance).

    Args:
        universe_id (str):
        place_id (str):
        instance_id (str):
        operation_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DmaasOperation | Status
    """

    return (
        await asyncio_detailed(
            universe_id=universe_id,
            place_id=place_id,
            instance_id=instance_id,
            operation_id=operation_id,
            client=client,
        )
    ).parsed
