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
{'x-roblox-stability': 'EXPERIMENTAL', 'x-roblox-rate-limits': {'perApiKeyOwner': {'period': 'MINUTE', 'maxInPeriod': 6000}}, 'x-roblox-scopes': [{'name': 'creator-hub:read', 'firstPartyOAuthOnly': True}], 'x-roblox-engine-usability': {'apiKeyWithHttpService': False}, 'x-roblox-primary-feature': 'Metadata'}
"""


from ...models.changelog_posts_response import ChangelogPostsResponse
from ...types import Unset


def _get_kwargs(
    *,
    tag: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    lang: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["tag"] = tag

    params["page"] = page

    params["pageSize"] = page_size

    params["lang"] = lang

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/creator-updates-api/v1/changelog/posts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ChangelogPostsResponse | None:
    if response.status_code == 200:
        response_200 = ChangelogPostsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ChangelogPostsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    tag: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    lang: str | Unset = UNSET,
) -> Response[Any | ChangelogPostsResponse]:
    """Fetches a paginated changelog feed. tag optionally narrows
    the result to posts carrying that tag. lang selects the
    language variant (defaults to `en_us`); see
    CreatorUpdatesApi.Common.ChangelogLanguageCodes for the supported set.

    Args:
        tag (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        lang (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ChangelogPostsResponse]
    """

    kwargs = _get_kwargs(
        tag=tag,
        page=page,
        page_size=page_size,
        lang=lang,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    tag: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    lang: str | Unset = UNSET,
) -> Any | ChangelogPostsResponse | None:
    """Fetches a paginated changelog feed. tag optionally narrows
    the result to posts carrying that tag. lang selects the
    language variant (defaults to `en_us`); see
    CreatorUpdatesApi.Common.ChangelogLanguageCodes for the supported set.

    Args:
        tag (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        lang (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ChangelogPostsResponse
    """

    return sync_detailed(
        client=client,
        tag=tag,
        page=page,
        page_size=page_size,
        lang=lang,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    tag: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    lang: str | Unset = UNSET,
) -> Response[Any | ChangelogPostsResponse]:
    """Fetches a paginated changelog feed. tag optionally narrows
    the result to posts carrying that tag. lang selects the
    language variant (defaults to `en_us`); see
    CreatorUpdatesApi.Common.ChangelogLanguageCodes for the supported set.

    Args:
        tag (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        lang (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ChangelogPostsResponse]
    """

    kwargs = _get_kwargs(
        tag=tag,
        page=page,
        page_size=page_size,
        lang=lang,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    tag: str | Unset = UNSET,
    page: int | Unset = 1,
    page_size: int | Unset = 50,
    lang: str | Unset = UNSET,
) -> Any | ChangelogPostsResponse | None:
    """Fetches a paginated changelog feed. tag optionally narrows
    the result to posts carrying that tag. lang selects the
    language variant (defaults to `en_us`); see
    CreatorUpdatesApi.Common.ChangelogLanguageCodes for the supported set.

    Args:
        tag (str | Unset):
        page (int | Unset):  Default: 1.
        page_size (int | Unset):  Default: 50.
        lang (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ChangelogPostsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            tag=tag,
            page=page,
            page_size=page_size,
            lang=lang,
        )
    ).parsed
