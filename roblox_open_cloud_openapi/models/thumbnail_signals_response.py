from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.thumbnail_signals_response_asset_results_type_0 import ThumbnailSignalsResponseAssetResultsType0


T = TypeVar("T", bound="ThumbnailSignalsResponse")


@_attrs_define
class ThumbnailSignalsResponse:
    """
    Attributes:
        asset_results (None | ThumbnailSignalsResponseAssetResultsType0 | Unset):
    """

    asset_results: None | ThumbnailSignalsResponseAssetResultsType0 | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.thumbnail_signals_response_asset_results_type_0 import ThumbnailSignalsResponseAssetResultsType0  # noqa: PLC0415

        asset_results: dict[str, Any] | None | Unset
        if isinstance(self.asset_results, Unset):
            asset_results = UNSET
        elif isinstance(self.asset_results, ThumbnailSignalsResponseAssetResultsType0):
            asset_results = self.asset_results.to_dict()
        else:
            asset_results = self.asset_results

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if asset_results is not UNSET:
            field_dict["assetResults"] = asset_results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.thumbnail_signals_response_asset_results_type_0 import ThumbnailSignalsResponseAssetResultsType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_asset_results(data: object) -> None | ThumbnailSignalsResponseAssetResultsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                asset_results_type_0 = ThumbnailSignalsResponseAssetResultsType0.from_dict(data)

                return asset_results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ThumbnailSignalsResponseAssetResultsType0 | Unset, data)

        asset_results = _parse_asset_results(d.pop("assetResults", UNSET))

        thumbnail_signals_response = cls(
            asset_results=asset_results,
        )

        return thumbnail_signals_response
