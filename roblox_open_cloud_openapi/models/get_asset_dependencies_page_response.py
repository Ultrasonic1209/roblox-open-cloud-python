from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_asset_dependencies_result import GetAssetDependenciesResult


T = TypeVar("T", bound="GetAssetDependenciesPageResponse")


@_attrs_define
class GetAssetDependenciesPageResponse:
    """Paginated response for the asset dependencies endpoint.

    Attributes:
        results (list[GetAssetDependenciesResult] | None): The dependency results for the current page.
        source_asset_version_number (int): The version number of the source asset that the dependencies were fetched
            for.
            This is the resolved version (i.e., the latest published version if none was specified on the request).
        has_more (bool | Unset): Whether there are more results after this page.
        next_page_token (None | str | Unset): Token to pass for the next page, or null if no more results.
    """

    results: list[GetAssetDependenciesResult] | None
    source_asset_version_number: int
    has_more: bool | Unset = UNSET
    next_page_token: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        results: list[dict[str, Any]] | None
        if isinstance(self.results, list):
            results = []
            for results_type_0_item_data in self.results:
                results_type_0_item = results_type_0_item_data.to_dict()
                results.append(results_type_0_item)

        else:
            results = self.results

        source_asset_version_number = self.source_asset_version_number

        has_more = self.has_more

        next_page_token: None | str | Unset
        if isinstance(self.next_page_token, Unset):
            next_page_token = UNSET
        else:
            next_page_token = self.next_page_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "results": results,
                "sourceAssetVersionNumber": source_asset_version_number,
            }
        )
        if has_more is not UNSET:
            field_dict["hasMore"] = has_more
        if next_page_token is not UNSET:
            field_dict["nextPageToken"] = next_page_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_asset_dependencies_result import GetAssetDependenciesResult  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_results(data: object) -> list[GetAssetDependenciesResult] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                results_type_0 = []
                _results_type_0 = data
                for results_type_0_item_data in _results_type_0:
                    results_type_0_item = GetAssetDependenciesResult.from_dict(results_type_0_item_data)

                    results_type_0.append(results_type_0_item)

                return results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GetAssetDependenciesResult] | None, data)

        results = _parse_results(d.pop("results"))

        source_asset_version_number = d.pop("sourceAssetVersionNumber")

        has_more = d.pop("hasMore", UNSET)

        def _parse_next_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_page_token = _parse_next_page_token(d.pop("nextPageToken", UNSET))

        get_asset_dependencies_page_response = cls(
            results=results,
            source_asset_version_number=source_asset_version_number,
            has_more=has_more,
            next_page_token=next_page_token,
        )

        return get_asset_dependencies_page_response
