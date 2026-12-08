from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LowEndAndroidCrashRateEvidence")


@_attrs_define
class LowEndAndroidCrashRateEvidence:
    """Evidence for low end Android crash rate insights.

    Attributes:
        most_crashed_place_name (str | Unset): DEPRECATED FIELDS
        crash_rate (float | Unset): Crash rates of low-end Android devices in the most crashed place
        low_end_android_crash_rate (float | Unset):
        ccu (float | Unset): CCUs across all places within the universe
        low_end_android_ccu (float | Unset):
        most_crashed_place_id (int | Unset): Place ID of the most crashed place that this insight is for.
    """

    most_crashed_place_name: str | Unset = UNSET
    crash_rate: float | Unset = UNSET
    low_end_android_crash_rate: float | Unset = UNSET
    ccu: float | Unset = UNSET
    low_end_android_ccu: float | Unset = UNSET
    most_crashed_place_id: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        most_crashed_place_name = self.most_crashed_place_name

        crash_rate = self.crash_rate

        low_end_android_crash_rate = self.low_end_android_crash_rate

        ccu = self.ccu

        low_end_android_ccu = self.low_end_android_ccu

        most_crashed_place_id = self.most_crashed_place_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if most_crashed_place_name is not UNSET:
            field_dict["mostCrashedPlaceName"] = most_crashed_place_name
        if crash_rate is not UNSET:
            field_dict["crashRate"] = crash_rate
        if low_end_android_crash_rate is not UNSET:
            field_dict["lowEndAndroidCrashRate"] = low_end_android_crash_rate
        if ccu is not UNSET:
            field_dict["ccu"] = ccu
        if low_end_android_ccu is not UNSET:
            field_dict["lowEndAndroidCcu"] = low_end_android_ccu
        if most_crashed_place_id is not UNSET:
            field_dict["mostCrashedPlaceId"] = most_crashed_place_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        most_crashed_place_name = d.pop("mostCrashedPlaceName", UNSET)

        crash_rate = d.pop("crashRate", UNSET)

        low_end_android_crash_rate = d.pop("lowEndAndroidCrashRate", UNSET)

        ccu = d.pop("ccu", UNSET)

        low_end_android_ccu = d.pop("lowEndAndroidCcu", UNSET)

        most_crashed_place_id = d.pop("mostCrashedPlaceId", UNSET)

        low_end_android_crash_rate_evidence = cls(
            most_crashed_place_name=most_crashed_place_name,
            crash_rate=crash_rate,
            low_end_android_crash_rate=low_end_android_crash_rate,
            ccu=ccu,
            low_end_android_ccu=low_end_android_ccu,
            most_crashed_place_id=most_crashed_place_id,
        )

        return low_end_android_crash_rate_evidence
