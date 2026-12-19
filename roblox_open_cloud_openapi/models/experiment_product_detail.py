from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.product_type import ProductType

T = TypeVar("T", bound="ExperimentProductDetail")


@_attrs_define
class ExperimentProductDetail:
    """Fully hydrated product detail for an experiment, with resolved product identifiers and metadata.

    Attributes:
        product_type (ProductType): Represents the product type for products
            that can be included in the experiment.
        product_identifier (str): Canonical product ID within the namespace.
        product_name (str): Name of the product (hydrated from DPS / game-passes).
        icon_asset_id (int | None): Icon image asset ID for the product, resolvable via the Thumbnails API.
        original_price_in_robux (int): Price before the experiment. Should always exist.
        new_price_in_robux (int | None): Recommended price after the experiment.
            Null if the experiment was cancelled before recommendations were generated.
        price_change_percent (float | None): Percentage change from original to new price (e.g., 20.0 for +20%, -10.0
            for -10%).
            Null if the experiment was cancelled before recommendations were generated.
    """

    product_type: ProductType
    product_identifier: str
    product_name: str
    icon_asset_id: int | None
    original_price_in_robux: int
    new_price_in_robux: int | None
    price_change_percent: float | None

    def to_dict(self) -> dict[str, Any]:
        product_type = self.product_type.value

        product_identifier = self.product_identifier

        product_name = self.product_name

        icon_asset_id: int | None
        icon_asset_id = self.icon_asset_id

        original_price_in_robux = self.original_price_in_robux

        new_price_in_robux: int | None
        new_price_in_robux = self.new_price_in_robux

        price_change_percent: float | None
        price_change_percent = self.price_change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "productType": product_type,
                "productIdentifier": product_identifier,
                "productName": product_name,
                "iconAssetId": icon_asset_id,
                "originalPriceInRobux": original_price_in_robux,
                "newPriceInRobux": new_price_in_robux,
                "priceChangePercent": price_change_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_type = ProductType(d.pop("productType"))

        product_identifier = d.pop("productIdentifier")

        product_name = d.pop("productName")

        def _parse_icon_asset_id(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        icon_asset_id = _parse_icon_asset_id(d.pop("iconAssetId"))

        original_price_in_robux = d.pop("originalPriceInRobux")

        def _parse_new_price_in_robux(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        new_price_in_robux = _parse_new_price_in_robux(d.pop("newPriceInRobux"))

        def _parse_price_change_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        price_change_percent = _parse_price_change_percent(d.pop("priceChangePercent"))

        experiment_product_detail = cls(
            product_type=product_type,
            product_identifier=product_identifier,
            product_name=product_name,
            icon_asset_id=icon_asset_id,
            original_price_in_robux=original_price_in_robux,
            new_price_in_robux=new_price_in_robux,
            price_change_percent=price_change_percent,
        )

        return experiment_product_detail
