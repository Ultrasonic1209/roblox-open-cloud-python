from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.publishing_fee_status_enum import PublishingFeeStatusEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishingFee")


@_attrs_define
class PublishingFee:
    """
    Attributes:
        status (PublishingFeeStatusEnum):
        can_view (bool):
        can_pay (bool):
        force_group_funds (bool):
        amount (int | None | Unset):
        paid_at (datetime.datetime | None | Unset):
        refund_available_at (datetime.datetime | None | Unset):
        refund_period_days (int | None | Unset):
    """

    status: PublishingFeeStatusEnum
    can_view: bool
    can_pay: bool
    force_group_funds: bool
    amount: int | None | Unset = UNSET
    paid_at: datetime.datetime | None | Unset = UNSET
    refund_available_at: datetime.datetime | None | Unset = UNSET
    refund_period_days: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        can_view = self.can_view

        can_pay = self.can_pay

        force_group_funds = self.force_group_funds

        amount: int | None | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        paid_at: None | str | Unset
        if isinstance(self.paid_at, Unset):
            paid_at = UNSET
        elif isinstance(self.paid_at, datetime.datetime):
            paid_at = self.paid_at.isoformat()
        else:
            paid_at = self.paid_at

        refund_available_at: None | str | Unset
        if isinstance(self.refund_available_at, Unset):
            refund_available_at = UNSET
        elif isinstance(self.refund_available_at, datetime.datetime):
            refund_available_at = self.refund_available_at.isoformat()
        else:
            refund_available_at = self.refund_available_at

        refund_period_days: int | None | Unset
        if isinstance(self.refund_period_days, Unset):
            refund_period_days = UNSET
        else:
            refund_period_days = self.refund_period_days

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "canView": can_view,
                "canPay": can_pay,
                "forceGroupFunds": force_group_funds,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if refund_available_at is not UNSET:
            field_dict["refundAvailableAt"] = refund_available_at
        if refund_period_days is not UNSET:
            field_dict["refundPeriodDays"] = refund_period_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = PublishingFeeStatusEnum(d.pop("status"))

        can_view = d.pop("canView")

        can_pay = d.pop("canPay")

        force_group_funds = d.pop("forceGroupFunds")

        def _parse_amount(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_paid_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                paid_at_type_0 = datetime.datetime.fromisoformat(data)

                return paid_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        paid_at = _parse_paid_at(d.pop("paidAt", UNSET))

        def _parse_refund_available_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                refund_available_at_type_0 = datetime.datetime.fromisoformat(data)

                return refund_available_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        refund_available_at = _parse_refund_available_at(d.pop("refundAvailableAt", UNSET))

        def _parse_refund_period_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        refund_period_days = _parse_refund_period_days(d.pop("refundPeriodDays", UNSET))

        publishing_fee = cls(
            status=status,
            can_view=can_view,
            can_pay=can_pay,
            force_group_funds=force_group_funds,
            amount=amount,
            paid_at=paid_at,
            refund_available_at=refund_available_at,
            refund_period_days=refund_period_days,
        )

        return publishing_fee
