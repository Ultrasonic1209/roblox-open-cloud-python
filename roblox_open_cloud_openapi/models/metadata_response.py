from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MetadataResponse")


@_attrs_define
class MetadataResponse:
    """Public transaction fee metadata sourced from service settings.

    Attributes:
        publishing_fee (int): Robux amount charged for the publish fee.
        publishing_fee_refund_period_days (int): Days before a publish-fee charge is eligible for refund.
        expedited_review_fee (int): Robux amount charged for expedited review.
        expedited_review_fee_refund_period_days (int): Days before an expedited charge is eligible for refund.
    """

    publishing_fee: int
    publishing_fee_refund_period_days: int
    expedited_review_fee: int
    expedited_review_fee_refund_period_days: int

    def to_dict(self) -> dict[str, Any]:
        publishing_fee = self.publishing_fee

        publishing_fee_refund_period_days = self.publishing_fee_refund_period_days

        expedited_review_fee = self.expedited_review_fee

        expedited_review_fee_refund_period_days = self.expedited_review_fee_refund_period_days

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "publishingFee": publishing_fee,
                "publishingFeeRefundPeriodDays": publishing_fee_refund_period_days,
                "expeditedReviewFee": expedited_review_fee,
                "expeditedReviewFeeRefundPeriodDays": expedited_review_fee_refund_period_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        publishing_fee = d.pop("publishingFee")

        publishing_fee_refund_period_days = d.pop("publishingFeeRefundPeriodDays")

        expedited_review_fee = d.pop("expeditedReviewFee")

        expedited_review_fee_refund_period_days = d.pop("expeditedReviewFeeRefundPeriodDays")

        metadata_response = cls(
            publishing_fee=publishing_fee,
            publishing_fee_refund_period_days=publishing_fee_refund_period_days,
            expedited_review_fee=expedited_review_fee,
            expedited_review_fee_refund_period_days=expedited_review_fee_refund_period_days,
        )

        return metadata_response
