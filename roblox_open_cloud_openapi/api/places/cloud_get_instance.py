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
{'x-long-running-operation-parameters': {'metadata': {'$ref': '#/components/schemas/GetInstanceMetadata'}, 'response': {'$ref': '#/components/schemas/Instance'}}, 'x-roblox-stability': 'BETA', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 45}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 90}}, 'x-roblox-scopes': [{'name': 'universe.place.instance:read', 'targetResourceSpecifier': 'universes', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Places'}
"""


from ...models.dmaas_operation import DmaasOperation
from ...models.status import Status


def _get_kwargs(
    universe_id: str,
    place_id: str,
    instance_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/universes/{universe_id}/places/{place_id}/instances/{instance_id}".format(
            universe_id=quote(str(universe_id), safe=""),
            place_id=quote(str(place_id), safe=""),
            instance_id=quote(str(instance_id), safe=""),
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
    *,
    client: AuthenticatedClient,
) -> Response[DmaasOperation | Status]:
    """Get Instance

     Gets an instance and its property data.

    The maximum supported response data size is 500,000 bytes. If this limit is
    exceeded, the returned `Operation` will be completed with an error result
    that has an error code of `422`.

    Args:
        universe_id (str):
        place_id (str):
        instance_id (str):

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
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    universe_id: str,
    place_id: str,
    instance_id: str,
    *,
    client: AuthenticatedClient,
) -> DmaasOperation | Status | None:
    """Get Instance

     Gets an instance and its property data.

    The maximum supported response data size is 500,000 bytes. If this limit is
    exceeded, the returned `Operation` will be completed with an error result
    that has an error code of `422`.

    Args:
        universe_id (str):
        place_id (str):
        instance_id (str):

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
        client=client,
    ).parsed


async def asyncio_detailed(
    universe_id: str,
    place_id: str,
    instance_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[DmaasOperation | Status]:
    """Get Instance

     Gets an instance and its property data.

    The maximum supported response data size is 500,000 bytes. If this limit is
    exceeded, the returned `Operation` will be completed with an error result
    that has an error code of `422`.

    Args:
        universe_id (str):
        place_id (str):
        instance_id (str):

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
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    universe_id: str,
    place_id: str,
    instance_id: str,
    *,
    client: AuthenticatedClient,
) -> DmaasOperation | Status | None:
    """Get Instance

     Gets an instance and its property data.

    The maximum supported response data size is 500,000 bytes. If this limit is
    exceeded, the returned `Operation` will be completed with an error result
    that has an error code of `422`.

    Args:
        universe_id (str):
        place_id (str):
        instance_id (str):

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
            client=client,
        )
    ).parsed
