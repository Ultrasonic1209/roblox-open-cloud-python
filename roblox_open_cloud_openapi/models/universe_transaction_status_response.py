from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.transaction_status_enum import TransactionStatusEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.core_content_transaction_api_timestamp import CoreContentTransactionApiTimestamp


T = TypeVar("T", bound="UniverseTransactionStatusResponse")


@_attrs_define
class UniverseTransactionStatusResponse:
    """Response for retrieving transaction status for a universe.

    Attributes:
        has_deposit (bool): Whether the creator has already paid the deposit.
        created_time (CoreContentTransactionApiTimestamp | None | Unset): Creation time of the matching pending/charged
            deposit transaction, if any.
        status (None | TransactionStatusEnum | Unset): Status of the matching deposit transaction, if any.
    """

    has_deposit: bool
    created_time: CoreContentTransactionApiTimestamp | None | Unset = UNSET
    status: None | TransactionStatusEnum | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.core_content_transaction_api_timestamp import CoreContentTransactionApiTimestamp  # noqa: PLC0415

        has_deposit = self.has_deposit

        created_time: dict[str, Any] | None | Unset
        if isinstance(self.created_time, Unset):
            created_time = UNSET
        elif isinstance(self.created_time, CoreContentTransactionApiTimestamp):
            created_time = self.created_time.to_dict()
        else:
            created_time = self.created_time

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        elif isinstance(self.status, TransactionStatusEnum):
            status = self.status.value
        else:
            status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "hasDeposit": has_deposit,
            }
        )
        if created_time is not UNSET:
            field_dict["createdTime"] = created_time
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.core_content_transaction_api_timestamp import CoreContentTransactionApiTimestamp  # noqa: PLC0415

        d = dict(src_dict)
        has_deposit = d.pop("hasDeposit")

        def _parse_created_time(data: object) -> CoreContentTransactionApiTimestamp | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                created_time_type_1 = CoreContentTransactionApiTimestamp.from_dict(data)

                return created_time_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CoreContentTransactionApiTimestamp | None | Unset, data)

        created_time = _parse_created_time(d.pop("createdTime", UNSET))

        def _parse_status(data: object) -> None | TransactionStatusEnum | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_type_1 = TransactionStatusEnum(data)

                return status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionStatusEnum | Unset, data)

        status = _parse_status(d.pop("status", UNSET))

        universe_transaction_status_response = cls(
            has_deposit=has_deposit,
            created_time=created_time,
            status=status,
        )

        return universe_transaction_status_response
