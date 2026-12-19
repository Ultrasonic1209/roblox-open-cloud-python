from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.roblox_groups_client_support_ticket_attachment_model_status import (
    RobloxGroupsClientSupportTicketAttachmentModelStatus,
)
from ..models.roblox_groups_client_support_ticket_attachment_model_ticket_category import (
    RobloxGroupsClientSupportTicketAttachmentModelTicketCategory,
)
from ..models.roblox_groups_client_support_ticket_attachment_model_type import (
    RobloxGroupsClientSupportTicketAttachmentModelType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RobloxGroupsClientSupportTicketAttachmentModel")


@_attrs_define
class RobloxGroupsClientSupportTicketAttachmentModel:
    """
    Attributes:
        ticket_id (str):
        universe_id (int):
        ticket_category (RobloxGroupsClientSupportTicketAttachmentModelTicketCategory):  ['Invalid' = 0, 'BugReport' =
            1, 'DataRestoreRequest' = 2, 'PurchasingIssue' = 3, 'Other' = 4]
        status (RobloxGroupsClientSupportTicketAttachmentModelStatus):  ['Invalid' = 0, 'Open' = 1, 'NeedsInfo' = 2,
            'Fixed' = 3, 'WontFix' = 4, 'CantFix' = 5, 'RobloxIssue' = 6]
        type_ (RobloxGroupsClientSupportTicketAttachmentModelType | Unset):  ['Media' = 0, 'CustomForm' = 1,
            'SupportTicket' = 2]
    """

    ticket_id: str
    universe_id: int
    ticket_category: RobloxGroupsClientSupportTicketAttachmentModelTicketCategory
    status: RobloxGroupsClientSupportTicketAttachmentModelStatus
    type_: RobloxGroupsClientSupportTicketAttachmentModelType | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ticket_id = self.ticket_id

        universe_id = self.universe_id

        ticket_category = self.ticket_category.value

        status = self.status.value

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ticketId": ticket_id,
                "universeId": universe_id,
                "ticketCategory": ticket_category,
                "status": status,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ticket_id = d.pop("ticketId")

        universe_id = d.pop("universeId")

        ticket_category = RobloxGroupsClientSupportTicketAttachmentModelTicketCategory(d.pop("ticketCategory"))

        status = RobloxGroupsClientSupportTicketAttachmentModelStatus(d.pop("status"))

        _type_ = d.pop("type", UNSET)
        type_: RobloxGroupsClientSupportTicketAttachmentModelType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = RobloxGroupsClientSupportTicketAttachmentModelType(_type_)

        roblox_groups_client_support_ticket_attachment_model = cls(
            ticket_id=ticket_id,
            universe_id=universe_id,
            ticket_category=ticket_category,
            status=status,
            type_=type_,
        )

        return roblox_groups_client_support_ticket_attachment_model
