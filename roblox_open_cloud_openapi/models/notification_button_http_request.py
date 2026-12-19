from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_button_http_request_headers_type_0 import NotificationButtonHttpRequestHeadersType0


T = TypeVar("T", bound="NotificationButtonHttpRequest")


@_attrs_define
class NotificationButtonHttpRequest:
    """An HTTP request sent when the user selects a notification button.

    Attributes:
        url (str): URL that receives the request.
        method (str): HTTP method used for the request.
        headers (None | NotificationButtonHttpRequestHeadersType0 | Unset): Optional headers included with the request.
        body (None | str | Unset): Optional request body.
    """

    url: str
    method: str
    headers: None | NotificationButtonHttpRequestHeadersType0 | Unset = UNSET
    body: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_button_http_request_headers_type_0 import NotificationButtonHttpRequestHeadersType0  # noqa: PLC0415

        url = self.url

        method = self.method

        headers: dict[str, Any] | None | Unset
        if isinstance(self.headers, Unset):
            headers = UNSET
        elif isinstance(self.headers, NotificationButtonHttpRequestHeadersType0):
            headers = self.headers.to_dict()
        else:
            headers = self.headers

        body: None | str | Unset
        if isinstance(self.body, Unset):
            body = UNSET
        else:
            body = self.body

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "url": url,
                "method": method,
            }
        )
        if headers is not UNSET:
            field_dict["headers"] = headers
        if body is not UNSET:
            field_dict["body"] = body

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_button_http_request_headers_type_0 import NotificationButtonHttpRequestHeadersType0  # noqa: PLC0415

        d = dict(src_dict)
        url = d.pop("url")

        method = d.pop("method")

        def _parse_headers(data: object) -> None | NotificationButtonHttpRequestHeadersType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                headers_type_0 = NotificationButtonHttpRequestHeadersType0.from_dict(data)

                return headers_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotificationButtonHttpRequestHeadersType0 | Unset, data)

        headers = _parse_headers(d.pop("headers", UNSET))

        def _parse_body(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        body = _parse_body(d.pop("body", UNSET))

        notification_button_http_request = cls(
            url=url,
            method=method,
            headers=headers,
            body=body,
        )

        return notification_button_http_request
