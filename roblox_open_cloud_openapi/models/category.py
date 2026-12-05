from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.option import Option


T = TypeVar("T", bound="Category")


@_attrs_define
class Category:
    """Represents the review categories such as upvote, downvote, and star ratings.
    Each category contains a list of review options with IDs and labels.

        Attributes:
            options (list[Option] | None):
            type_ (None | str | Unset):
            label (None | str | Unset):
            allows_multiple_selections (bool | Unset):
    """

    options: list[Option] | None
    type_: None | str | Unset = UNSET
    label: None | str | Unset = UNSET
    allows_multiple_selections: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        options: list[dict[str, Any]] | None
        if isinstance(self.options, list):
            options = []
            for options_type_0_item_data in self.options:
                options_type_0_item = options_type_0_item_data.to_dict()
                options.append(options_type_0_item)

        else:
            options = self.options

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        allows_multiple_selections = self.allows_multiple_selections

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "options": options,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_
        if label is not UNSET:
            field_dict["label"] = label
        if allows_multiple_selections is not UNSET:
            field_dict["allows_multiple_selections"] = allows_multiple_selections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.option import Option  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_options(data: object) -> list[Option] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                options_type_0 = []
                _options_type_0 = data
                for options_type_0_item_data in _options_type_0:
                    options_type_0_item = Option.from_dict(options_type_0_item_data)

                    options_type_0.append(options_type_0_item)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Option] | None, data)

        options = _parse_options(d.pop("options"))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))

        allows_multiple_selections = d.pop("allows_multiple_selections", UNSET)

        category = cls(
            options=options,
            type_=type_,
            label=label,
            allows_multiple_selections=allows_multiple_selections,
        )

        return category
