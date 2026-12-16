from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.transaction_variant_enum import TransactionVariantEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="DepositRequest")


@_attrs_define
class DepositRequest:
    """Request body for creating a universe transaction deposit.

    Attributes:
        variant (None | TransactionVariantEnum | Unset): Optional transaction variant. Defaults to PublishFee when
            omitted.
        use_group_funds (bool | None | Unset): When the universe is group-owned, charge the group's funds instead of the
            group owner's personal funds.
            Ignored for user-owned universes. Defaults to false (personal funds), matching historical behavior.
    """

    variant: None | TransactionVariantEnum | Unset = UNSET
    use_group_funds: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        variant: None | str | Unset
        if isinstance(self.variant, Unset):
            variant = UNSET
        elif isinstance(self.variant, TransactionVariantEnum):
            variant = self.variant.value
        else:
            variant = self.variant

        use_group_funds: bool | None | Unset
        if isinstance(self.use_group_funds, Unset):
            use_group_funds = UNSET
        else:
            use_group_funds = self.use_group_funds

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if variant is not UNSET:
            field_dict["variant"] = variant
        if use_group_funds is not UNSET:
            field_dict["useGroupFunds"] = use_group_funds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_variant(data: object) -> None | TransactionVariantEnum | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_type_1 = TransactionVariantEnum(data)

                return variant_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionVariantEnum | Unset, data)

        variant = _parse_variant(d.pop("variant", UNSET))

        def _parse_use_group_funds(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        use_group_funds = _parse_use_group_funds(d.pop("useGroupFunds", UNSET))

        deposit_request = cls(
            variant=variant,
            use_group_funds=use_group_funds,
        )

        return deposit_request
