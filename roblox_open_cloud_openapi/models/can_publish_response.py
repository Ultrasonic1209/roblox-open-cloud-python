from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.can_publish_response_result_type_0 import CanPublishResponseResultType0


T = TypeVar("T", bound="CanPublishResponse")


@_attrs_define
class CanPublishResponse:
    """
    Attributes:
        result (CanPublishResponseResultType0 | None | Unset):
    """

    result: CanPublishResponseResultType0 | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.can_publish_response_result_type_0 import CanPublishResponseResultType0  # noqa: PLC0415

        result: dict[str, Any] | None | Unset
        if isinstance(self.result, Unset):
            result = UNSET
        elif isinstance(self.result, CanPublishResponseResultType0):
            result = self.result.to_dict()
        else:
            result = self.result

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.can_publish_response_result_type_0 import CanPublishResponseResultType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_result(data: object) -> CanPublishResponseResultType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                result_type_0 = CanPublishResponseResultType0.from_dict(data)

                return result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CanPublishResponseResultType0 | None | Unset, data)

        result = _parse_result(d.pop("result", UNSET))

        can_publish_response = cls(
            result=result,
        )

        return can_publish_response
