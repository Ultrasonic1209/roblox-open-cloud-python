from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_response import AgentResponse
    from ..models.generic_currency_response import GenericCurrencyResponse
    from ..models.robux_rate_breakdown import RobuxRateBreakdown
    from ..models.transaction_details_response import TransactionDetailsResponse


T = TypeVar("T", bound="TransactionRecordResponse")


@_attrs_define
class TransactionRecordResponse:
    """Response model for a virtual economy transaction record.

    Attributes:
        id (int | Unset): The ID of the transaction.
        id_hash (None | str | Unset): The hashed database id of the transaction.
        transaction_type (None | str | Unset): The type of the transaction
        created (datetime.datetime | Unset): The timestamp the transaction occurred.
        is_pending (bool | Unset): Whether or not the transaction is pending.
        agent (AgentResponse | None | Unset): The other agent in the transaction. Can be a user or a group.
        recipient (AgentResponse | None | Unset): Who received the gift, on a gifted purchase only. On a purchase, agent
            is the seller, so this field names
            the recipient. It's null on every other transaction, including the seller's Sale transaction for the same
            gift, and can be null on a gifted purchase too. When it's null, show the transaction without a recipient
            name instead of hiding it.
        details (None | TransactionDetailsResponse | Unset): The transaction details. Includes different information
            based on transaction type.
        currency (GenericCurrencyResponse | None | Unset): The transaction's currency amount and type.
        purchase_token (None | str | Unset): The Purchase Token. Populated only for Virtual Purchasing records.
        transaction_subtype (None | str | Unset): A more specific subtype within the transaction type, or null if there
            isn't one. The current values are
            TransferCommission and Gift. Gift appears on both the buyer's Purchase transaction and the seller's Sale
            transaction, so use transactionType to tell whether the user gained or spent Robux. Treat an unrecognized
            value as null.
        robux_rate_breakdown (None | RobuxRateBreakdown | Unset):
    """

    id: int | Unset = UNSET
    id_hash: None | str | Unset = UNSET
    transaction_type: None | str | Unset = UNSET
    created: datetime.datetime | Unset = UNSET
    is_pending: bool | Unset = UNSET
    agent: AgentResponse | None | Unset = UNSET
    recipient: AgentResponse | None | Unset = UNSET
    details: None | TransactionDetailsResponse | Unset = UNSET
    currency: GenericCurrencyResponse | None | Unset = UNSET
    purchase_token: None | str | Unset = UNSET
    transaction_subtype: None | str | Unset = UNSET
    robux_rate_breakdown: None | RobuxRateBreakdown | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_response import AgentResponse  # noqa: PLC0415
        from ..models.generic_currency_response import GenericCurrencyResponse  # noqa: PLC0415
        from ..models.robux_rate_breakdown import RobuxRateBreakdown  # noqa: PLC0415
        from ..models.transaction_details_response import TransactionDetailsResponse  # noqa: PLC0415

        id = self.id

        id_hash: None | str | Unset
        if isinstance(self.id_hash, Unset):
            id_hash = UNSET
        else:
            id_hash = self.id_hash

        transaction_type: None | str | Unset
        if isinstance(self.transaction_type, Unset):
            transaction_type = UNSET
        else:
            transaction_type = self.transaction_type

        created: str | Unset = UNSET
        if not isinstance(self.created, Unset):
            created = self.created.isoformat()

        is_pending = self.is_pending

        agent: dict[str, Any] | None | Unset
        if isinstance(self.agent, Unset):
            agent = UNSET
        elif isinstance(self.agent, AgentResponse):
            agent = self.agent.to_dict()
        else:
            agent = self.agent

        recipient: dict[str, Any] | None | Unset
        if isinstance(self.recipient, Unset):
            recipient = UNSET
        elif isinstance(self.recipient, AgentResponse):
            recipient = self.recipient.to_dict()
        else:
            recipient = self.recipient

        details: dict[str, Any] | None | Unset
        if isinstance(self.details, Unset):
            details = UNSET
        elif isinstance(self.details, TransactionDetailsResponse):
            details = self.details.to_dict()
        else:
            details = self.details

        currency: dict[str, Any] | None | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        elif isinstance(self.currency, GenericCurrencyResponse):
            currency = self.currency.to_dict()
        else:
            currency = self.currency

        purchase_token: None | str | Unset
        if isinstance(self.purchase_token, Unset):
            purchase_token = UNSET
        else:
            purchase_token = self.purchase_token

        transaction_subtype: None | str | Unset
        if isinstance(self.transaction_subtype, Unset):
            transaction_subtype = UNSET
        else:
            transaction_subtype = self.transaction_subtype

        robux_rate_breakdown: dict[str, Any] | None | Unset
        if isinstance(self.robux_rate_breakdown, Unset):
            robux_rate_breakdown = UNSET
        elif isinstance(self.robux_rate_breakdown, RobuxRateBreakdown):
            robux_rate_breakdown = self.robux_rate_breakdown.to_dict()
        else:
            robux_rate_breakdown = self.robux_rate_breakdown

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if id_hash is not UNSET:
            field_dict["idHash"] = id_hash
        if transaction_type is not UNSET:
            field_dict["transactionType"] = transaction_type
        if created is not UNSET:
            field_dict["created"] = created
        if is_pending is not UNSET:
            field_dict["isPending"] = is_pending
        if agent is not UNSET:
            field_dict["agent"] = agent
        if recipient is not UNSET:
            field_dict["recipient"] = recipient
        if details is not UNSET:
            field_dict["details"] = details
        if currency is not UNSET:
            field_dict["currency"] = currency
        if purchase_token is not UNSET:
            field_dict["purchaseToken"] = purchase_token
        if transaction_subtype is not UNSET:
            field_dict["transactionSubtype"] = transaction_subtype
        if robux_rate_breakdown is not UNSET:
            field_dict["robuxRateBreakdown"] = robux_rate_breakdown

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_response import AgentResponse  # noqa: PLC0415
        from ..models.generic_currency_response import GenericCurrencyResponse  # noqa: PLC0415
        from ..models.robux_rate_breakdown import RobuxRateBreakdown  # noqa: PLC0415
        from ..models.transaction_details_response import TransactionDetailsResponse  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        def _parse_id_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id_hash = _parse_id_hash(d.pop("idHash", UNSET))

        def _parse_transaction_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transaction_type = _parse_transaction_type(d.pop("transactionType", UNSET))

        _created = d.pop("created", UNSET)
        created: datetime.datetime | Unset
        if isinstance(_created, Unset):
            created = UNSET
        else:
            created = datetime.datetime.fromisoformat(_created)

        is_pending = d.pop("isPending", UNSET)

        def _parse_agent(data: object) -> AgentResponse | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                agent_type_1 = AgentResponse.from_dict(data)

                return agent_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentResponse | None | Unset, data)

        agent = _parse_agent(d.pop("agent", UNSET))

        def _parse_recipient(data: object) -> AgentResponse | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recipient_type_1 = AgentResponse.from_dict(data)

                return recipient_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgentResponse | None | Unset, data)

        recipient = _parse_recipient(d.pop("recipient", UNSET))

        def _parse_details(data: object) -> None | TransactionDetailsResponse | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                details_type_1 = TransactionDetailsResponse.from_dict(data)

                return details_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TransactionDetailsResponse | Unset, data)

        details = _parse_details(d.pop("details", UNSET))

        def _parse_currency(data: object) -> GenericCurrencyResponse | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                currency_type_1 = GenericCurrencyResponse.from_dict(data)

                return currency_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GenericCurrencyResponse | None | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_purchase_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchase_token = _parse_purchase_token(d.pop("purchaseToken", UNSET))

        def _parse_transaction_subtype(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transaction_subtype = _parse_transaction_subtype(d.pop("transactionSubtype", UNSET))

        def _parse_robux_rate_breakdown(data: object) -> None | RobuxRateBreakdown | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                robux_rate_breakdown_type_1 = RobuxRateBreakdown.from_dict(data)

                return robux_rate_breakdown_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RobuxRateBreakdown | Unset, data)

        robux_rate_breakdown = _parse_robux_rate_breakdown(d.pop("robuxRateBreakdown", UNSET))

        transaction_record_response = cls(
            id=id,
            id_hash=id_hash,
            transaction_type=transaction_type,
            created=created,
            is_pending=is_pending,
            agent=agent,
            recipient=recipient,
            details=details,
            currency=currency,
            purchase_token=purchase_token,
            transaction_subtype=transaction_subtype,
            robux_rate_breakdown=robux_rate_breakdown,
        )

        return transaction_record_response
