from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GenerateMaterialRequest")


@_attrs_define
class GenerateMaterialRequest:
    """The request response

    Attributes:
        text_prompt (None | str | Unset): Text prompt to generate the material with
        samples (int | None | Unset): Number of samples to request
    """

    text_prompt: None | str | Unset = UNSET
    samples: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text_prompt: None | str | Unset
        if isinstance(self.text_prompt, Unset):
            text_prompt = UNSET
        else:
            text_prompt = self.text_prompt

        samples: int | None | Unset
        if isinstance(self.samples, Unset):
            samples = UNSET
        else:
            samples = self.samples

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if text_prompt is not UNSET:
            field_dict["textPrompt"] = text_prompt
        if samples is not UNSET:
            field_dict["samples"] = samples

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_text_prompt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text_prompt = _parse_text_prompt(d.pop("textPrompt", UNSET))

        def _parse_samples(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        samples = _parse_samples(d.pop("samples", UNSET))

        generate_material_request = cls(
            text_prompt=text_prompt,
            samples=samples,
        )

        return generate_material_request
