from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.developer_subscription_product_api_response_model import DeveloperSubscriptionProductApiResponseModel


T = TypeVar("T", bound="GetDeveloperSubscriptionProductsByUniverseResponse")


@_attrs_define
class GetDeveloperSubscriptionProductsByUniverseResponse:
    """The response model for the GetDeveloperSubscriptionProductsByUniverse operation.

    Attributes:
        developer_subscriptions (list[DeveloperSubscriptionProductApiResponseModel] | None | Unset): The developer
            subscriptions for the current cursor.
        previous_cursor (None | str | Unset): The previous selection cursor.
        next_cursor (None | str | Unset): The next selection cursor.
        has_more_results (bool | Unset): Indicates whether there are more developer subscriptions for the particular
            universe.
    """

    developer_subscriptions: list[DeveloperSubscriptionProductApiResponseModel] | None | Unset = UNSET
    previous_cursor: None | str | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    has_more_results: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        developer_subscriptions: list[dict[str, Any]] | None | Unset
        if isinstance(self.developer_subscriptions, Unset):
            developer_subscriptions = UNSET
        elif isinstance(self.developer_subscriptions, list):
            developer_subscriptions = []
            for developer_subscriptions_type_0_item_data in self.developer_subscriptions:
                developer_subscriptions_type_0_item = developer_subscriptions_type_0_item_data.to_dict()
                developer_subscriptions.append(developer_subscriptions_type_0_item)

        else:
            developer_subscriptions = self.developer_subscriptions

        previous_cursor: None | str | Unset
        if isinstance(self.previous_cursor, Unset):
            previous_cursor = UNSET
        else:
            previous_cursor = self.previous_cursor

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        has_more_results = self.has_more_results

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if developer_subscriptions is not UNSET:
            field_dict["developerSubscriptions"] = developer_subscriptions
        if previous_cursor is not UNSET:
            field_dict["previousCursor"] = previous_cursor
        if next_cursor is not UNSET:
            field_dict["nextCursor"] = next_cursor
        if has_more_results is not UNSET:
            field_dict["hasMoreResults"] = has_more_results

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.developer_subscription_product_api_response_model import (
            DeveloperSubscriptionProductApiResponseModel,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_developer_subscriptions(
            data: object,
        ) -> list[DeveloperSubscriptionProductApiResponseModel] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                developer_subscriptions_type_0 = []
                _developer_subscriptions_type_0 = data
                for developer_subscriptions_type_0_item_data in _developer_subscriptions_type_0:
                    developer_subscriptions_type_0_item = DeveloperSubscriptionProductApiResponseModel.from_dict(
                        developer_subscriptions_type_0_item_data
                    )

                    developer_subscriptions_type_0.append(developer_subscriptions_type_0_item)

                return developer_subscriptions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DeveloperSubscriptionProductApiResponseModel] | None | Unset, data)

        developer_subscriptions = _parse_developer_subscriptions(d.pop("developerSubscriptions", UNSET))

        def _parse_previous_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        previous_cursor = _parse_previous_cursor(d.pop("previousCursor", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("nextCursor", UNSET))

        has_more_results = d.pop("hasMoreResults", UNSET)

        get_developer_subscription_products_by_universe_response = cls(
            developer_subscriptions=developer_subscriptions,
            previous_cursor=previous_cursor,
            next_cursor=next_cursor,
            has_more_results=has_more_results,
        )

        return get_developer_subscription_products_by_universe_response
