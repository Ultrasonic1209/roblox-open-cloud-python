from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_dependencies_child_filter import AssetDependenciesChildFilter
    from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier


T = TypeVar("T", bound="GetAssetDependenciesRequest")


@_attrs_define
class GetAssetDependenciesRequest:
    """Request model for getting the dependencies of an asset with pagination.

    Attributes:
        source_asset_identifier (ExternalSourceAssetIdentifier | None): The
            CreatorAssetToolingApi.Models.Assets.ExternalSourceAssetIdentifier of the asset that the dependencies should be
            returned for.
        page_size (int): The maximum number of results per page (1-500).
        page_token (None | str | Unset): Cursor from a previous response for fetching the next page. Null for the first
            page.
        filter_ (AssetDependenciesChildFilter | None | Unset): Optional filter. At most one field should be set.
    """

    source_asset_identifier: ExternalSourceAssetIdentifier | None
    page_size: int
    page_token: None | str | Unset = UNSET
    filter_: AssetDependenciesChildFilter | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.asset_dependencies_child_filter import AssetDependenciesChildFilter  # noqa: PLC0415
        from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier  # noqa: PLC0415

        source_asset_identifier: dict[str, Any] | None
        if isinstance(self.source_asset_identifier, ExternalSourceAssetIdentifier):
            source_asset_identifier = self.source_asset_identifier.to_dict()
        else:
            source_asset_identifier = self.source_asset_identifier

        page_size = self.page_size

        page_token: None | str | Unset
        if isinstance(self.page_token, Unset):
            page_token = UNSET
        else:
            page_token = self.page_token

        filter_: dict[str, Any] | None | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        elif isinstance(self.filter_, AssetDependenciesChildFilter):
            filter_ = self.filter_.to_dict()
        else:
            filter_ = self.filter_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sourceAssetIdentifier": source_asset_identifier,
                "pageSize": page_size,
            }
        )
        if page_token is not UNSET:
            field_dict["pageToken"] = page_token
        if filter_ is not UNSET:
            field_dict["filter"] = filter_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_dependencies_child_filter import AssetDependenciesChildFilter  # noqa: PLC0415
        from ..models.external_source_asset_identifier import ExternalSourceAssetIdentifier  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_source_asset_identifier(data: object) -> ExternalSourceAssetIdentifier | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_asset_identifier_type_1 = ExternalSourceAssetIdentifier.from_dict(data)

                return source_asset_identifier_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExternalSourceAssetIdentifier | None, data)

        source_asset_identifier = _parse_source_asset_identifier(d.pop("sourceAssetIdentifier"))

        page_size = d.pop("pageSize")

        def _parse_page_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        page_token = _parse_page_token(d.pop("pageToken", UNSET))

        def _parse_filter_(data: object) -> AssetDependenciesChildFilter | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                filter_type_1 = AssetDependenciesChildFilter.from_dict(data)

                return filter_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AssetDependenciesChildFilter | None | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        get_asset_dependencies_request = cls(
            source_asset_identifier=source_asset_identifier,
            page_size=page_size,
            page_token=page_token,
            filter_=filter_,
        )

        return get_asset_dependencies_request
