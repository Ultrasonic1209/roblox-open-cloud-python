from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="Metadata")


@_attrs_define
class Metadata:
    """Represents metadata for the review submission form, including disclaimers and button labels.

    Attributes:
        form_title_label (None | str | Unset):
        disclaimer_label (None | str | Unset):
        submit_button_label (None | str | Unset):
        cancel_button_label (None | str | Unset):
    """

    form_title_label: None | str | Unset = UNSET
    disclaimer_label: None | str | Unset = UNSET
    submit_button_label: None | str | Unset = UNSET
    cancel_button_label: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        form_title_label: None | str | Unset
        if isinstance(self.form_title_label, Unset):
            form_title_label = UNSET
        else:
            form_title_label = self.form_title_label

        disclaimer_label: None | str | Unset
        if isinstance(self.disclaimer_label, Unset):
            disclaimer_label = UNSET
        else:
            disclaimer_label = self.disclaimer_label

        submit_button_label: None | str | Unset
        if isinstance(self.submit_button_label, Unset):
            submit_button_label = UNSET
        else:
            submit_button_label = self.submit_button_label

        cancel_button_label: None | str | Unset
        if isinstance(self.cancel_button_label, Unset):
            cancel_button_label = UNSET
        else:
            cancel_button_label = self.cancel_button_label

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if form_title_label is not UNSET:
            field_dict["form_title_label"] = form_title_label
        if disclaimer_label is not UNSET:
            field_dict["disclaimer_label"] = disclaimer_label
        if submit_button_label is not UNSET:
            field_dict["submit_button_label"] = submit_button_label
        if cancel_button_label is not UNSET:
            field_dict["cancel_button_label"] = cancel_button_label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_form_title_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        form_title_label = _parse_form_title_label(d.pop("form_title_label", UNSET))

        def _parse_disclaimer_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        disclaimer_label = _parse_disclaimer_label(d.pop("disclaimer_label", UNSET))

        def _parse_submit_button_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        submit_button_label = _parse_submit_button_label(d.pop("submit_button_label", UNSET))

        def _parse_cancel_button_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_button_label = _parse_cancel_button_label(d.pop("cancel_button_label", UNSET))

        metadata = cls(
            form_title_label=form_title_label,
            disclaimer_label=disclaimer_label,
            submit_button_label=submit_button_label,
            cancel_button_label=cancel_button_label,
        )

        return metadata
