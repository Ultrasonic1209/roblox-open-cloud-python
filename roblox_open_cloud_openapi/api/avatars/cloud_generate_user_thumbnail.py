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
{'x-roblox-stability': 'STABLE', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 1000}, 'perOauth2Authorization': {'period': 'MINUTE', 'maxInPeriod': 10}, 'perIp': {'period': 'MINUTE', 'maxInPeriod': 1000}}, 'x-roblox-engine-usability': {'apiKeyWithHttpService': True}, 'x-roblox-primary-feature': 'Avatars'}
"""


from ...models.cloud_generate_user_thumbnail_format import CloudGenerateUserThumbnailFormat
from ...models.cloud_generate_user_thumbnail_shape import CloudGenerateUserThumbnailShape
from ...models.open_cloud_users_operation import OpenCloudUsersOperation
from ...types import Unset


def _get_kwargs(
    user_id: str,
    *,
    size: int | Unset = 0,
    format_: CloudGenerateUserThumbnailFormat | Unset = CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED,
    shape: CloudGenerateUserThumbnailShape | Unset = CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["size"] = size

    json_format_: str | Unset = UNSET
    if not isinstance(format_, Unset):
        json_format_ = format_.value

    params["format"] = json_format_

    json_shape: str | Unset = UNSET
    if not isinstance(shape, Unset):
        json_shape = shape.value

    params["shape"] = json_shape

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/cloud/v2/users/{user_id}:generateThumbnail".format(
            user_id=quote(str(user_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> OpenCloudUsersOperation | None:
    if response.status_code == 200:
        response_200 = OpenCloudUsersOperation.from_dict(response.json())

        return response_200

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[OpenCloudUsersOperation]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    size: int | Unset = 0,
    format_: CloudGenerateUserThumbnailFormat | Unset = CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED,
    shape: CloudGenerateUserThumbnailShape | Unset = CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED,
) -> Response[OpenCloudUsersOperation]:
    """Generate User Thumbnail

     Generates and returns the URL for the user's avatar thumbnail.

    This is a long-running operation: the response is an `Operation` object.
    Poll the operation using its returned `path` until `done` is `true`. A
    completed operation contains either `response` or `error`:

    - If `response` is set, `response.imageUri` contains the thumbnail URL.
    - If `error` is set, the thumbnail couldn't be generated and `response` is
      not set. `error.code` and `error.message` describe the reason.

    Always check for `error` before reading `response.imageUri`. See
    [Get User Thumbnail Generation Operation](https://create.roblox.com/docs/cloud/reference/features/us
    ers#Cloud_GetUserThumbnailGenerationOperation).

    Args:
        user_id (str):
        size (int | Unset):  Default: 0.
        format_ (CloudGenerateUserThumbnailFormat | Unset): Define the format of the thumbnail.
            Default: CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED.
        shape (CloudGenerateUserThumbnailShape | Unset): Define the shape of the thumbnail.
            Default: CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenCloudUsersOperation]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        size=size,
        format_=format_,
        shape=shape,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    user_id: str,
    *,
    client: AuthenticatedClient,
    size: int | Unset = 0,
    format_: CloudGenerateUserThumbnailFormat | Unset = CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED,
    shape: CloudGenerateUserThumbnailShape | Unset = CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED,
) -> OpenCloudUsersOperation | None:
    """Generate User Thumbnail

     Generates and returns the URL for the user's avatar thumbnail.

    This is a long-running operation: the response is an `Operation` object.
    Poll the operation using its returned `path` until `done` is `true`. A
    completed operation contains either `response` or `error`:

    - If `response` is set, `response.imageUri` contains the thumbnail URL.
    - If `error` is set, the thumbnail couldn't be generated and `response` is
      not set. `error.code` and `error.message` describe the reason.

    Always check for `error` before reading `response.imageUri`. See
    [Get User Thumbnail Generation Operation](https://create.roblox.com/docs/cloud/reference/features/us
    ers#Cloud_GetUserThumbnailGenerationOperation).

    Args:
        user_id (str):
        size (int | Unset):  Default: 0.
        format_ (CloudGenerateUserThumbnailFormat | Unset): Define the format of the thumbnail.
            Default: CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED.
        shape (CloudGenerateUserThumbnailShape | Unset): Define the shape of the thumbnail.
            Default: CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenCloudUsersOperation
    """

    return sync_detailed(
        user_id=user_id,
        client=client,
        size=size,
        format_=format_,
        shape=shape,
    ).parsed


async def asyncio_detailed(
    user_id: str,
    *,
    client: AuthenticatedClient,
    size: int | Unset = 0,
    format_: CloudGenerateUserThumbnailFormat | Unset = CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED,
    shape: CloudGenerateUserThumbnailShape | Unset = CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED,
) -> Response[OpenCloudUsersOperation]:
    """Generate User Thumbnail

     Generates and returns the URL for the user's avatar thumbnail.

    This is a long-running operation: the response is an `Operation` object.
    Poll the operation using its returned `path` until `done` is `true`. A
    completed operation contains either `response` or `error`:

    - If `response` is set, `response.imageUri` contains the thumbnail URL.
    - If `error` is set, the thumbnail couldn't be generated and `response` is
      not set. `error.code` and `error.message` describe the reason.

    Always check for `error` before reading `response.imageUri`. See
    [Get User Thumbnail Generation Operation](https://create.roblox.com/docs/cloud/reference/features/us
    ers#Cloud_GetUserThumbnailGenerationOperation).

    Args:
        user_id (str):
        size (int | Unset):  Default: 0.
        format_ (CloudGenerateUserThumbnailFormat | Unset): Define the format of the thumbnail.
            Default: CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED.
        shape (CloudGenerateUserThumbnailShape | Unset): Define the shape of the thumbnail.
            Default: CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenCloudUsersOperation]
    """

    kwargs = _get_kwargs(
        user_id=user_id,
        size=size,
        format_=format_,
        shape=shape,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    user_id: str,
    *,
    client: AuthenticatedClient,
    size: int | Unset = 0,
    format_: CloudGenerateUserThumbnailFormat | Unset = CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED,
    shape: CloudGenerateUserThumbnailShape | Unset = CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED,
) -> OpenCloudUsersOperation | None:
    """Generate User Thumbnail

     Generates and returns the URL for the user's avatar thumbnail.

    This is a long-running operation: the response is an `Operation` object.
    Poll the operation using its returned `path` until `done` is `true`. A
    completed operation contains either `response` or `error`:

    - If `response` is set, `response.imageUri` contains the thumbnail URL.
    - If `error` is set, the thumbnail couldn't be generated and `response` is
      not set. `error.code` and `error.message` describe the reason.

    Always check for `error` before reading `response.imageUri`. See
    [Get User Thumbnail Generation Operation](https://create.roblox.com/docs/cloud/reference/features/us
    ers#Cloud_GetUserThumbnailGenerationOperation).

    Args:
        user_id (str):
        size (int | Unset):  Default: 0.
        format_ (CloudGenerateUserThumbnailFormat | Unset): Define the format of the thumbnail.
            Default: CloudGenerateUserThumbnailFormat.FORMAT_UNSPECIFIED.
        shape (CloudGenerateUserThumbnailShape | Unset): Define the shape of the thumbnail.
            Default: CloudGenerateUserThumbnailShape.SHAPE_UNSPECIFIED.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenCloudUsersOperation
    """

    return (
        await asyncio_detailed(
            user_id=user_id,
            client=client,
            size=size,
            format_=format_,
            shape=shape,
        )
    ).parsed
