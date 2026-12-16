from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreateUniverseTransactionResponse")


@_attrs_define
class CreateUniverseTransactionResponse:
    """Response for creating a universe deposit transaction.

    Attributes:
        deposit_robux_amount (int): Robux amount charged for this deposit.
    """

    deposit_robux_amount: int

    def to_dict(self) -> dict[str, Any]:
        deposit_robux_amount = self.deposit_robux_amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "depositRobuxAmount": deposit_robux_amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        deposit_robux_amount = d.pop("depositRobuxAmount")

        create_universe_transaction_response = cls(
            deposit_robux_amount=deposit_robux_amount,
        )

        return create_universe_transaction_response
