from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.universe_audience_reach_enum import UniverseAudienceReachEnum

if TYPE_CHECKING:
    from ..models.audience_reach_notice_key_enum_notice import AudienceReachNoticeKeyEnumNotice
    from ..models.content_maturity import ContentMaturity
    from ..models.creator_reach import CreatorReach
    from ..models.highly_engaged_players import HighlyEngagedPlayers
    from ..models.publishing_fee import PublishingFee


T = TypeVar("T", bound="GetUniverseAudienceReachResponse")


@_attrs_define
class GetUniverseAudienceReachResponse:
    """
    Attributes:
        universe_audience_reach (UniverseAudienceReachEnum):
        creator_reach (CreatorReach):
        content_maturity (ContentMaturity):
        refundable_publishing_fee (PublishingFee):
        expedited_publishing_fee (PublishingFee):
        highly_engaged_players (HighlyEngagedPlayers):
        notices (list[AudienceReachNoticeKeyEnumNotice]):
    """

    universe_audience_reach: UniverseAudienceReachEnum
    creator_reach: CreatorReach
    content_maturity: ContentMaturity
    refundable_publishing_fee: PublishingFee
    expedited_publishing_fee: PublishingFee
    highly_engaged_players: HighlyEngagedPlayers
    notices: list[AudienceReachNoticeKeyEnumNotice]

    def to_dict(self) -> dict[str, Any]:
        universe_audience_reach = self.universe_audience_reach.value

        creator_reach = self.creator_reach.to_dict()

        content_maturity = self.content_maturity.to_dict()

        refundable_publishing_fee = self.refundable_publishing_fee.to_dict()

        expedited_publishing_fee = self.expedited_publishing_fee.to_dict()

        highly_engaged_players = self.highly_engaged_players.to_dict()

        notices = []
        for notices_item_data in self.notices:
            notices_item = notices_item_data.to_dict()
            notices.append(notices_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "universeAudienceReach": universe_audience_reach,
                "creatorReach": creator_reach,
                "contentMaturity": content_maturity,
                "refundablePublishingFee": refundable_publishing_fee,
                "expeditedPublishingFee": expedited_publishing_fee,
                "highlyEngagedPlayers": highly_engaged_players,
                "notices": notices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audience_reach_notice_key_enum_notice import AudienceReachNoticeKeyEnumNotice  # noqa: PLC0415
        from ..models.content_maturity import ContentMaturity  # noqa: PLC0415
        from ..models.creator_reach import CreatorReach  # noqa: PLC0415
        from ..models.highly_engaged_players import HighlyEngagedPlayers  # noqa: PLC0415
        from ..models.publishing_fee import PublishingFee  # noqa: PLC0415

        d = dict(src_dict)
        universe_audience_reach = UniverseAudienceReachEnum(d.pop("universeAudienceReach"))

        creator_reach = CreatorReach.from_dict(d.pop("creatorReach"))

        content_maturity = ContentMaturity.from_dict(d.pop("contentMaturity"))

        refundable_publishing_fee = PublishingFee.from_dict(d.pop("refundablePublishingFee"))

        expedited_publishing_fee = PublishingFee.from_dict(d.pop("expeditedPublishingFee"))

        highly_engaged_players = HighlyEngagedPlayers.from_dict(d.pop("highlyEngagedPlayers"))

        notices = []
        _notices = d.pop("notices")
        for notices_item_data in _notices:
            notices_item = AudienceReachNoticeKeyEnumNotice.from_dict(notices_item_data)

            notices.append(notices_item)

        get_universe_audience_reach_response = cls(
            universe_audience_reach=universe_audience_reach,
            creator_reach=creator_reach,
            content_maturity=content_maturity,
            refundable_publishing_fee=refundable_publishing_fee,
            expedited_publishing_fee=expedited_publishing_fee,
            highly_engaged_players=highly_engaged_players,
            notices=notices,
        )

        return get_universe_audience_reach_response
