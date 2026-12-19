from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.purchase_rev_share_payout import PurchaseRevSharePayout


T = TypeVar("T", bound="RevShareStatModel")


@_attrs_define
class RevShareStatModel:
    """RevShare payout stat by platform and price tier.

    Attributes:
        web_rev_share_payout (None | PurchaseRevSharePayout | Unset): RevShare payout by web/ desktop platform.
        app_store_rev_share_payout (None | PurchaseRevSharePayout | Unset): RevShare payout by appStore/ mobile
            platform.
    """

    web_rev_share_payout: None | PurchaseRevSharePayout | Unset = UNSET
    app_store_rev_share_payout: None | PurchaseRevSharePayout | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.purchase_rev_share_payout import PurchaseRevSharePayout  # noqa: PLC0415

        web_rev_share_payout: dict[str, Any] | None | Unset
        if isinstance(self.web_rev_share_payout, Unset):
            web_rev_share_payout = UNSET
        elif isinstance(self.web_rev_share_payout, PurchaseRevSharePayout):
            web_rev_share_payout = self.web_rev_share_payout.to_dict()
        else:
            web_rev_share_payout = self.web_rev_share_payout

        app_store_rev_share_payout: dict[str, Any] | None | Unset
        if isinstance(self.app_store_rev_share_payout, Unset):
            app_store_rev_share_payout = UNSET
        elif isinstance(self.app_store_rev_share_payout, PurchaseRevSharePayout):
            app_store_rev_share_payout = self.app_store_rev_share_payout.to_dict()
        else:
            app_store_rev_share_payout = self.app_store_rev_share_payout

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if web_rev_share_payout is not UNSET:
            field_dict["webRevSharePayout"] = web_rev_share_payout
        if app_store_rev_share_payout is not UNSET:
            field_dict["appStoreRevSharePayout"] = app_store_rev_share_payout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.purchase_rev_share_payout import PurchaseRevSharePayout  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_web_rev_share_payout(data: object) -> None | PurchaseRevSharePayout | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                web_rev_share_payout_type_1 = PurchaseRevSharePayout.from_dict(data)

                return web_rev_share_payout_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PurchaseRevSharePayout | Unset, data)

        web_rev_share_payout = _parse_web_rev_share_payout(d.pop("webRevSharePayout", UNSET))

        def _parse_app_store_rev_share_payout(data: object) -> None | PurchaseRevSharePayout | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                app_store_rev_share_payout_type_1 = PurchaseRevSharePayout.from_dict(data)

                return app_store_rev_share_payout_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PurchaseRevSharePayout | Unset, data)

        app_store_rev_share_payout = _parse_app_store_rev_share_payout(d.pop("appStoreRevSharePayout", UNSET))

        rev_share_stat_model = cls(
            web_rev_share_payout=web_rev_share_payout,
            app_store_rev_share_payout=app_store_rev_share_payout,
        )

        return rev_share_stat_model
