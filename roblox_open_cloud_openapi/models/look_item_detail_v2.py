from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.catalog_item_restriction import CatalogItemRestriction
from ..models.no_price_status import NoPriceStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.avatar_asset_meta import AvatarAssetMeta
    from ..models.discount_information import DiscountInformation
    from ..models.look_api_creator import LookApiCreator
    from ..models.look_bundle_item import LookBundleItem
    from ..models.timed_option_for_hydration import TimedOptionForHydration


T = TypeVar("T", bound="LookItemDetailV2")


@_attrs_define
class LookItemDetailV2:
    """An asset that is part of a look, complete with details required for purchase.

    Attributes:
        id (int | Unset):
        name (None | str | Unset):
        description (None | str | Unset):
        price_in_robux (int | None | Unset):
        discount_information (DiscountInformation | None | Unset): Discount details for the price shown in PriceInRobux.
        collectible_item_id (None | str | Unset):
        collectible_product_id (None | str | Unset):
        is_purchasable (bool | Unset):
        quantity_owned (int | Unset):
        asset_type (int | None | Unset):
        bundle_type (int | None | Unset):
        creator (LookApiCreator | None | Unset): Creator of an asset or bundle, curator of a look / avatar.
        assets_in_bundle (list[LookBundleItem] | None | Unset):
        no_price_status (None | NoPriceStatus | Unset):
        item_restrictions (list[CatalogItemRestriction] | None | Unset):
        item_type (None | str | Unset):
        meta (AvatarAssetMeta | None | Unset): How the asset is layered and fitted on the avatar.
        supports_head_shapes (bool | None | Unset):
        timed_options (list[TimedOptionForHydration] | None | Unset): Timed options for the item.
        is_plus_exclusive (bool | None | Unset): True when the item is Roblox Plus exclusive. Omitted otherwise.
    """

    id: int | Unset = UNSET
    name: None | str | Unset = UNSET
    description: None | str | Unset = UNSET
    price_in_robux: int | None | Unset = UNSET
    discount_information: DiscountInformation | None | Unset = UNSET
    collectible_item_id: None | str | Unset = UNSET
    collectible_product_id: None | str | Unset = UNSET
    is_purchasable: bool | Unset = UNSET
    quantity_owned: int | Unset = UNSET
    asset_type: int | None | Unset = UNSET
    bundle_type: int | None | Unset = UNSET
    creator: LookApiCreator | None | Unset = UNSET
    assets_in_bundle: list[LookBundleItem] | None | Unset = UNSET
    no_price_status: None | NoPriceStatus | Unset = UNSET
    item_restrictions: list[CatalogItemRestriction] | None | Unset = UNSET
    item_type: None | str | Unset = UNSET
    meta: AvatarAssetMeta | None | Unset = UNSET
    supports_head_shapes: bool | None | Unset = UNSET
    timed_options: list[TimedOptionForHydration] | None | Unset = UNSET
    is_plus_exclusive: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.avatar_asset_meta import AvatarAssetMeta  # noqa: PLC0415
        from ..models.discount_information import DiscountInformation  # noqa: PLC0415
        from ..models.look_api_creator import LookApiCreator  # noqa: PLC0415

        id = self.id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        price_in_robux: int | None | Unset
        if isinstance(self.price_in_robux, Unset):
            price_in_robux = UNSET
        else:
            price_in_robux = self.price_in_robux

        discount_information: dict[str, Any] | None | Unset
        if isinstance(self.discount_information, Unset):
            discount_information = UNSET
        elif isinstance(self.discount_information, DiscountInformation):
            discount_information = self.discount_information.to_dict()
        else:
            discount_information = self.discount_information

        collectible_item_id: None | str | Unset
        if isinstance(self.collectible_item_id, Unset):
            collectible_item_id = UNSET
        else:
            collectible_item_id = self.collectible_item_id

        collectible_product_id: None | str | Unset
        if isinstance(self.collectible_product_id, Unset):
            collectible_product_id = UNSET
        else:
            collectible_product_id = self.collectible_product_id

        is_purchasable = self.is_purchasable

        quantity_owned = self.quantity_owned

        asset_type: int | None | Unset
        if isinstance(self.asset_type, Unset):
            asset_type = UNSET
        else:
            asset_type = self.asset_type

        bundle_type: int | None | Unset
        if isinstance(self.bundle_type, Unset):
            bundle_type = UNSET
        else:
            bundle_type = self.bundle_type

        creator: dict[str, Any] | None | Unset
        if isinstance(self.creator, Unset):
            creator = UNSET
        elif isinstance(self.creator, LookApiCreator):
            creator = self.creator.to_dict()
        else:
            creator = self.creator

        assets_in_bundle: list[dict[str, Any]] | None | Unset
        if isinstance(self.assets_in_bundle, Unset):
            assets_in_bundle = UNSET
        elif isinstance(self.assets_in_bundle, list):
            assets_in_bundle = []
            for assets_in_bundle_type_0_item_data in self.assets_in_bundle:
                assets_in_bundle_type_0_item = assets_in_bundle_type_0_item_data.to_dict()
                assets_in_bundle.append(assets_in_bundle_type_0_item)

        else:
            assets_in_bundle = self.assets_in_bundle

        no_price_status: None | str | Unset
        if isinstance(self.no_price_status, Unset):
            no_price_status = UNSET
        elif isinstance(self.no_price_status, NoPriceStatus):
            no_price_status = self.no_price_status.value
        else:
            no_price_status = self.no_price_status

        item_restrictions: list[str] | None | Unset
        if isinstance(self.item_restrictions, Unset):
            item_restrictions = UNSET
        elif isinstance(self.item_restrictions, list):
            item_restrictions = []
            for item_restrictions_type_0_item_data in self.item_restrictions:
                item_restrictions_type_0_item = item_restrictions_type_0_item_data.value
                item_restrictions.append(item_restrictions_type_0_item)

        else:
            item_restrictions = self.item_restrictions

        item_type: None | str | Unset
        if isinstance(self.item_type, Unset):
            item_type = UNSET
        else:
            item_type = self.item_type

        meta: dict[str, Any] | None | Unset
        if isinstance(self.meta, Unset):
            meta = UNSET
        elif isinstance(self.meta, AvatarAssetMeta):
            meta = self.meta.to_dict()
        else:
            meta = self.meta

        supports_head_shapes: bool | None | Unset
        if isinstance(self.supports_head_shapes, Unset):
            supports_head_shapes = UNSET
        else:
            supports_head_shapes = self.supports_head_shapes

        timed_options: list[dict[str, Any]] | None | Unset
        if isinstance(self.timed_options, Unset):
            timed_options = UNSET
        elif isinstance(self.timed_options, list):
            timed_options = []
            for timed_options_type_0_item_data in self.timed_options:
                timed_options_type_0_item = timed_options_type_0_item_data.to_dict()
                timed_options.append(timed_options_type_0_item)

        else:
            timed_options = self.timed_options

        is_plus_exclusive: bool | None | Unset
        if isinstance(self.is_plus_exclusive, Unset):
            is_plus_exclusive = UNSET
        else:
            is_plus_exclusive = self.is_plus_exclusive

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if price_in_robux is not UNSET:
            field_dict["priceInRobux"] = price_in_robux
        if discount_information is not UNSET:
            field_dict["discountInformation"] = discount_information
        if collectible_item_id is not UNSET:
            field_dict["collectibleItemId"] = collectible_item_id
        if collectible_product_id is not UNSET:
            field_dict["collectibleProductId"] = collectible_product_id
        if is_purchasable is not UNSET:
            field_dict["isPurchasable"] = is_purchasable
        if quantity_owned is not UNSET:
            field_dict["quantityOwned"] = quantity_owned
        if asset_type is not UNSET:
            field_dict["assetType"] = asset_type
        if bundle_type is not UNSET:
            field_dict["bundleType"] = bundle_type
        if creator is not UNSET:
            field_dict["creator"] = creator
        if assets_in_bundle is not UNSET:
            field_dict["assetsInBundle"] = assets_in_bundle
        if no_price_status is not UNSET:
            field_dict["noPriceStatus"] = no_price_status
        if item_restrictions is not UNSET:
            field_dict["itemRestrictions"] = item_restrictions
        if item_type is not UNSET:
            field_dict["itemType"] = item_type
        if meta is not UNSET:
            field_dict["meta"] = meta
        if supports_head_shapes is not UNSET:
            field_dict["supportsHeadShapes"] = supports_head_shapes
        if timed_options is not UNSET:
            field_dict["timedOptions"] = timed_options
        if is_plus_exclusive is not UNSET:
            field_dict["isPlusExclusive"] = is_plus_exclusive

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.avatar_asset_meta import AvatarAssetMeta  # noqa: PLC0415
        from ..models.discount_information import DiscountInformation  # noqa: PLC0415
        from ..models.look_api_creator import LookApiCreator  # noqa: PLC0415
        from ..models.look_bundle_item import LookBundleItem  # noqa: PLC0415
        from ..models.timed_option_for_hydration import TimedOptionForHydration  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_price_in_robux(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_in_robux = _parse_price_in_robux(d.pop("priceInRobux", UNSET))

        def _parse_discount_information(data: object) -> DiscountInformation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                discount_information_type_1 = DiscountInformation.from_dict(data)

                return discount_information_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscountInformation | None | Unset, data)

        discount_information = _parse_discount_information(d.pop("discountInformation", UNSET))

        def _parse_collectible_item_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        collectible_item_id = _parse_collectible_item_id(d.pop("collectibleItemId", UNSET))

        def _parse_collectible_product_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        collectible_product_id = _parse_collectible_product_id(d.pop("collectibleProductId", UNSET))

        is_purchasable = d.pop("isPurchasable", UNSET)

        quantity_owned = d.pop("quantityOwned", UNSET)

        def _parse_asset_type(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        asset_type = _parse_asset_type(d.pop("assetType", UNSET))

        def _parse_bundle_type(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bundle_type = _parse_bundle_type(d.pop("bundleType", UNSET))

        def _parse_creator(data: object) -> LookApiCreator | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                creator_type_1 = LookApiCreator.from_dict(data)

                return creator_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LookApiCreator | None | Unset, data)

        creator = _parse_creator(d.pop("creator", UNSET))

        def _parse_assets_in_bundle(data: object) -> list[LookBundleItem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                assets_in_bundle_type_0 = []
                _assets_in_bundle_type_0 = data
                for assets_in_bundle_type_0_item_data in _assets_in_bundle_type_0:
                    assets_in_bundle_type_0_item = LookBundleItem.from_dict(assets_in_bundle_type_0_item_data)

                    assets_in_bundle_type_0.append(assets_in_bundle_type_0_item)

                return assets_in_bundle_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LookBundleItem] | None | Unset, data)

        assets_in_bundle = _parse_assets_in_bundle(d.pop("assetsInBundle", UNSET))

        def _parse_no_price_status(data: object) -> None | NoPriceStatus | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                no_price_status_type_1 = NoPriceStatus(data)

                return no_price_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NoPriceStatus | Unset, data)

        no_price_status = _parse_no_price_status(d.pop("noPriceStatus", UNSET))

        def _parse_item_restrictions(data: object) -> list[CatalogItemRestriction] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                item_restrictions_type_0 = []
                _item_restrictions_type_0 = data
                for item_restrictions_type_0_item_data in _item_restrictions_type_0:
                    item_restrictions_type_0_item = CatalogItemRestriction(item_restrictions_type_0_item_data)

                    item_restrictions_type_0.append(item_restrictions_type_0_item)

                return item_restrictions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CatalogItemRestriction] | None | Unset, data)

        item_restrictions = _parse_item_restrictions(d.pop("itemRestrictions", UNSET))

        def _parse_item_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        item_type = _parse_item_type(d.pop("itemType", UNSET))

        def _parse_meta(data: object) -> AvatarAssetMeta | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                meta_type_1 = AvatarAssetMeta.from_dict(data)

                return meta_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AvatarAssetMeta | None | Unset, data)

        meta = _parse_meta(d.pop("meta", UNSET))

        def _parse_supports_head_shapes(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        supports_head_shapes = _parse_supports_head_shapes(d.pop("supportsHeadShapes", UNSET))

        def _parse_timed_options(data: object) -> list[TimedOptionForHydration] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                timed_options_type_0 = []
                _timed_options_type_0 = data
                for timed_options_type_0_item_data in _timed_options_type_0:
                    timed_options_type_0_item = TimedOptionForHydration.from_dict(timed_options_type_0_item_data)

                    timed_options_type_0.append(timed_options_type_0_item)

                return timed_options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TimedOptionForHydration] | None | Unset, data)

        timed_options = _parse_timed_options(d.pop("timedOptions", UNSET))

        def _parse_is_plus_exclusive(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_plus_exclusive = _parse_is_plus_exclusive(d.pop("isPlusExclusive", UNSET))

        look_item_detail_v2 = cls(
            id=id,
            name=name,
            description=description,
            price_in_robux=price_in_robux,
            discount_information=discount_information,
            collectible_item_id=collectible_item_id,
            collectible_product_id=collectible_product_id,
            is_purchasable=is_purchasable,
            quantity_owned=quantity_owned,
            asset_type=asset_type,
            bundle_type=bundle_type,
            creator=creator,
            assets_in_bundle=assets_in_bundle,
            no_price_status=no_price_status,
            item_restrictions=item_restrictions,
            item_type=item_type,
            meta=meta,
            supports_head_shapes=supports_head_shapes,
            timed_options=timed_options,
            is_plus_exclusive=is_plus_exclusive,
        )

        return look_item_detail_v2
