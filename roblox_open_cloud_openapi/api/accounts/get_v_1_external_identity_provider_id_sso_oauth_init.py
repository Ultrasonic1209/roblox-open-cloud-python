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


from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response

"""
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


from ...types import Unset


def _get_kwargs(
    identity_provider_id: int,
    *,
    post_authentication_intent_id: str,
    supports_link_candidate: bool | Unset = False,
    pioneer_place_id: int | Unset = UNSET,
    supports_challenge: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["postAuthenticationIntentId"] = post_authentication_intent_id

    params["supportsLinkCandidate"] = supports_link_candidate

    params["pioneerPlaceId"] = pioneer_place_id

    params["supportsChallenge"] = supports_challenge

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "https://auth.roblox.com/v1/external/{identity_provider_id}/sso/oauth/init".format(
            identity_provider_id=quote(str(identity_provider_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Any | None:
    if response.status_code == 302:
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
    identity_provider_id: int,
    *,
    client: AuthenticatedClient,
    post_authentication_intent_id: str,
    supports_link_candidate: bool | Unset = False,
    pioneer_place_id: int | Unset = UNSET,
    supports_challenge: bool | Unset = False,
) -> Response[Any]:
    """Signs a user up for Roblox and links the account to the authenticated external provider ID via
    OAuth.

     The intent and the deep link scheme are stored with the PKCE secrets rather than accepted at the
    callback,
    where they would let anyone turn a plain web login into a redirect carrying a live session.

    Args:
        identity_provider_id (int):
        post_authentication_intent_id (str):
        supports_link_candidate (bool | Unset):  Default: False.
        pioneer_place_id (int | Unset):
        supports_challenge (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        identity_provider_id=identity_provider_id,
        post_authentication_intent_id=post_authentication_intent_id,
        supports_link_candidate=supports_link_candidate,
        pioneer_place_id=pioneer_place_id,
        supports_challenge=supports_challenge,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    identity_provider_id: int,
    *,
    client: AuthenticatedClient,
    post_authentication_intent_id: str,
    supports_link_candidate: bool | Unset = False,
    pioneer_place_id: int | Unset = UNSET,
    supports_challenge: bool | Unset = False,
) -> Response[Any]:
    """Signs a user up for Roblox and links the account to the authenticated external provider ID via
    OAuth.

     The intent and the deep link scheme are stored with the PKCE secrets rather than accepted at the
    callback,
    where they would let anyone turn a plain web login into a redirect carrying a live session.

    Args:
        identity_provider_id (int):
        post_authentication_intent_id (str):
        supports_link_candidate (bool | Unset):  Default: False.
        pioneer_place_id (int | Unset):
        supports_challenge (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        identity_provider_id=identity_provider_id,
        post_authentication_intent_id=post_authentication_intent_id,
        supports_link_candidate=supports_link_candidate,
        pioneer_place_id=pioneer_place_id,
        supports_challenge=supports_challenge,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
