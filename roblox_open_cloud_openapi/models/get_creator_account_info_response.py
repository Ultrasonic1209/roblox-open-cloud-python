from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.creator_account_info import CreatorAccountInfo


T = TypeVar("T", bound="GetCreatorAccountInfoResponse")


@_attrs_define
class GetCreatorAccountInfoResponse:
    """
    Attributes:
        creator_account_info (CreatorAccountInfo | None | Unset):
    """

    creator_account_info: CreatorAccountInfo | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.creator_account_info import CreatorAccountInfo  # noqa: PLC0415

        creator_account_info: dict[str, Any] | None | Unset
        if isinstance(self.creator_account_info, Unset):
            creator_account_info = UNSET
        elif isinstance(self.creator_account_info, CreatorAccountInfo):
            creator_account_info = self.creator_account_info.to_dict()
        else:
            creator_account_info = self.creator_account_info

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if creator_account_info is not UNSET:
            field_dict["creatorAccountInfo"] = creator_account_info

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.creator_account_info import CreatorAccountInfo  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_creator_account_info(data: object) -> CreatorAccountInfo | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                creator_account_info_type_1 = CreatorAccountInfo.from_dict(data)

                return creator_account_info_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreatorAccountInfo | None | Unset, data)

        creator_account_info = _parse_creator_account_info(d.pop("creatorAccountInfo", UNSET))

        get_creator_account_info_response = cls(
            creator_account_info=creator_account_info,
        )

        return get_creator_account_info_response
