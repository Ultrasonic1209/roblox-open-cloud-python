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
{'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Accounts'}
"""


from ...models.roblox_two_step_verification_api_enable_verify_authenticator_request import (
    RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest,
)
from ...models.roblox_two_step_verification_api_enable_verify_authenticator_response import (
    RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse,
)


def _get_kwargs(
    user_id: int,
    *,
    body: RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "https://twostepverification.roblox.com/v1/users/{user_id}/configuration/authenticator/enable-verify".format(
            user_id=quote(str(user_id), safe=""),
        ),
    }

    if isinstance(body, RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "text/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse | None:
    if response.status_code == 200:
        response_200 = RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = cast(Any, None)
        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | Unset = UNSET,
) -> Response[Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse]:
    """Finishes enabling authenticator-based two step verification for the specified user.

     Enabling authenticator-based two step verification requires two parts to help ensure
    the user has properly stored the authenticator key in their authenticator app.

    Args:
        user_id (int):
        body (RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest): Request parameters
            for authenticator enabling-verify.
        body (RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest): Request parameters
            for authenticator enabling-verify.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | Unset = UNSET,
) -> Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse | None:
    """Finishes enabling authenticator-based two step verification for the specified user.

     Enabling authenticator-based two step verification requires two parts to help ensure
    the user has properly stored the authenticator key in their authenticator app.

    Args:
        user_id (int):
        body (RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest): Request parameters
            for authenticator enabling-verify.
        body (RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest): Request parameters
            for authenticator enabling-verify.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | Unset = UNSET,
) -> Response[Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse]:
    """Finishes enabling authenticator-based two step verification for the specified user.

     Enabling authenticator-based two step verification requires two parts to help ensure
    the user has properly stored the authenticator key in their authenticator app.

    Args:
        user_id (int):
        body (RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest): Request parameters
            for authenticator enabling-verify.
        body (RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest): Request parameters
            for authenticator enabling-verify.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: int,
    *,
    client: AuthenticatedClient,
    body: RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest
    | Unset = UNSET,
) -> Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse | None:
    """Finishes enabling authenticator-based two step verification for the specified user.

     Enabling authenticator-based two step verification requires two parts to help ensure
    the user has properly stored the authenticator key in their authenticator app.

    Args:
        user_id (int):
        body (RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest): Request parameters
            for authenticator enabling-verify.
        body (RobloxTwoStepVerificationApiEnableVerifyAuthenticatorRequest): Request parameters
            for authenticator enabling-verify.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | RobloxTwoStepVerificationApiEnableVerifyAuthenticatorResponse
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            body=body,
        )
    ).parsed
