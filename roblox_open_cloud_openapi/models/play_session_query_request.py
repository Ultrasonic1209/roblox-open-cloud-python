from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.exit_reason import ExitReason
from ..models.operating_system import OperatingSystem
from ..models.platform import Platform
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.numeric_range_filter import NumericRangeFilter


T = TypeVar("T", bound="PlaySessionQueryRequest")


@_attrs_define
class PlaySessionQueryRequest:
    """Filters applied when listing the play sessions of a universe. The universe comes from the
    route, not from this body. Every filter is optional. A filter that lists several values matches
    a session that has any one of them, and all filters are combined with AND.

    There is no paging. A query returns at most 500 of the most recently started matching sessions.
    `totalCount` is how many matched, exact up to 10,000, where 10,000 means at least 10,000.
    Narrow the time window to see older ones.

        Attributes:
            start_time (datetime.datetime | None | Unset): Inclusive lower bound on session start time. When omitted,
                defaults to 31 days before
                UniverseSessionMetadataService.PlaySessions.PlaySessionQueryRequest.EndTime, but not earlier than 31 days before
                now. An explicit value cannot
                be in the future or older than 31 days, and the window it forms with
                UniverseSessionMetadataService.PlaySessions.PlaySessionQueryRequest.EndTime
                cannot be longer than 31 days.
            end_time (datetime.datetime | None | Unset): Inclusive upper bound on session start time. Defaults to now.
            play_session_ids (list[str] | None | Unset): Sessions to include, by id. Each value must be a hyphenated GUID,
                such as
                `aaaaaaaa-bbbb-cccc-dddd-eeeeeeeeeeee`. At most 100 values.
            place_ids (list[int] | None | Unset): Places to include. Each value must be a positive number, or `-1` for a
                place created
                while the experience is running. At most 100 values.
            place_versions (list[int] | None | Unset): Place versions to include. Each value must be zero or a positive
                number. Version
                `0` is the version recorded for a place created while the experience is running.
                At most 100 values.
            job_ids (list[str] | None | Unset): Game server jobs to include. A session matches when its `JobId` is any of
                these.
                Values cannot be blank. At most 100 values.
            platforms (list[Platform] | None | Unset): Client platforms to include. At most 100 values.
            operating_systems (list[OperatingSystem] | None | Unset): Client operating systems to include. At most 100
                values.
            exit_reasons (list[ExitReason] | None | Unset): Exit reasons to include. At most 100 values.
            custom_event_names (list[str] | None | Unset): Custom event names to include. A session matches when it carries
                any of these, not all of
                them. Values cannot be blank. At most 100 values.
            funnel_name (None | str | Unset): Funnel name to include. A session matches when it includes this funnel. Cannot
                be blank.
                At most one name.
            largest_step (int | None | Unset): Exact largest step
                UniverseSessionMetadataService.PlaySessions.PlaySessionQueryRequest.FunnelName must have reached. Requires
                UniverseSessionMetadataService.PlaySessions.PlaySessionQueryRequest.FunnelName. When omitted, the query matches
                the funnel name only.
                When set, it also requires a nested funnel progress entry with this name and step.
            has_player_support_request (bool | None | Unset): When true, only sessions that have at least one player support
                request. When false, only
                sessions that have none. Omit to include both.
            has_session_log (bool | None | Unset): When true, only sessions that have a session log. When false, only
                sessions that do not.
                A session with no recorded value is treated as having no log. Omit to include both.
            has_micro_profiler (bool | None | Unset): When true, only sessions that have a MicroProfiler capture. When
                false, only sessions that
                do not. A session with no recorded value is treated as having none. Omit to include both.
            has_scene_analysis (bool | None | Unset): When true, only sessions that have a Scene Analysis capture. When
                false, only sessions that
                do not. A session with no recorded value is treated as having none. Omit to include both.
            min_fps (None | NumericRangeFilter | Unset): Range the session's lowest observed frame rate must fall in.
            client_used_memory_megabytes (None | NumericRangeFilter | Unset): Range the session's peak client memory usage,
                in megabytes, must fall in.
            client_device_ram_megabytes (None | NumericRangeFilter | Unset): Range the client device's total RAM, in
                megabytes, must fall in.
            duration_milliseconds (None | NumericRangeFilter | Unset): Range the session's duration, in milliseconds, must
                fall in. Active sessions are matched on
                how long they have been running so far, so they can satisfy this filter too.
    """

    start_time: datetime.datetime | None | Unset = UNSET
    end_time: datetime.datetime | None | Unset = UNSET
    play_session_ids: list[str] | None | Unset = UNSET
    place_ids: list[int] | None | Unset = UNSET
    place_versions: list[int] | None | Unset = UNSET
    job_ids: list[str] | None | Unset = UNSET
    platforms: list[Platform] | None | Unset = UNSET
    operating_systems: list[OperatingSystem] | None | Unset = UNSET
    exit_reasons: list[ExitReason] | None | Unset = UNSET
    custom_event_names: list[str] | None | Unset = UNSET
    funnel_name: None | str | Unset = UNSET
    largest_step: int | None | Unset = UNSET
    has_player_support_request: bool | None | Unset = UNSET
    has_session_log: bool | None | Unset = UNSET
    has_micro_profiler: bool | None | Unset = UNSET
    has_scene_analysis: bool | None | Unset = UNSET
    min_fps: None | NumericRangeFilter | Unset = UNSET
    client_used_memory_megabytes: None | NumericRangeFilter | Unset = UNSET
    client_device_ram_megabytes: None | NumericRangeFilter | Unset = UNSET
    duration_milliseconds: None | NumericRangeFilter | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.numeric_range_filter import NumericRangeFilter  # noqa: PLC0415

        start_time: None | str | Unset
        if isinstance(self.start_time, Unset):
            start_time = UNSET
        elif isinstance(self.start_time, datetime.datetime):
            start_time = self.start_time.isoformat()
        else:
            start_time = self.start_time

        end_time: None | str | Unset
        if isinstance(self.end_time, Unset):
            end_time = UNSET
        elif isinstance(self.end_time, datetime.datetime):
            end_time = self.end_time.isoformat()
        else:
            end_time = self.end_time

        play_session_ids: list[str] | None | Unset
        if isinstance(self.play_session_ids, Unset):
            play_session_ids = UNSET
        elif isinstance(self.play_session_ids, list):
            play_session_ids = self.play_session_ids

        else:
            play_session_ids = self.play_session_ids

        place_ids: list[int] | None | Unset
        if isinstance(self.place_ids, Unset):
            place_ids = UNSET
        elif isinstance(self.place_ids, list):
            place_ids = self.place_ids

        else:
            place_ids = self.place_ids

        place_versions: list[int] | None | Unset
        if isinstance(self.place_versions, Unset):
            place_versions = UNSET
        elif isinstance(self.place_versions, list):
            place_versions = self.place_versions

        else:
            place_versions = self.place_versions

        job_ids: list[str] | None | Unset
        if isinstance(self.job_ids, Unset):
            job_ids = UNSET
        elif isinstance(self.job_ids, list):
            job_ids = self.job_ids

        else:
            job_ids = self.job_ids

        platforms: list[str] | None | Unset
        if isinstance(self.platforms, Unset):
            platforms = UNSET
        elif isinstance(self.platforms, list):
            platforms = []
            for platforms_type_0_item_data in self.platforms:
                platforms_type_0_item = platforms_type_0_item_data.value
                platforms.append(platforms_type_0_item)

        else:
            platforms = self.platforms

        operating_systems: list[str] | None | Unset
        if isinstance(self.operating_systems, Unset):
            operating_systems = UNSET
        elif isinstance(self.operating_systems, list):
            operating_systems = []
            for operating_systems_type_0_item_data in self.operating_systems:
                operating_systems_type_0_item = operating_systems_type_0_item_data.value
                operating_systems.append(operating_systems_type_0_item)

        else:
            operating_systems = self.operating_systems

        exit_reasons: list[str] | None | Unset
        if isinstance(self.exit_reasons, Unset):
            exit_reasons = UNSET
        elif isinstance(self.exit_reasons, list):
            exit_reasons = []
            for exit_reasons_type_0_item_data in self.exit_reasons:
                exit_reasons_type_0_item = exit_reasons_type_0_item_data.value
                exit_reasons.append(exit_reasons_type_0_item)

        else:
            exit_reasons = self.exit_reasons

        custom_event_names: list[str] | None | Unset
        if isinstance(self.custom_event_names, Unset):
            custom_event_names = UNSET
        elif isinstance(self.custom_event_names, list):
            custom_event_names = self.custom_event_names

        else:
            custom_event_names = self.custom_event_names

        funnel_name: None | str | Unset
        if isinstance(self.funnel_name, Unset):
            funnel_name = UNSET
        else:
            funnel_name = self.funnel_name

        largest_step: int | None | Unset
        if isinstance(self.largest_step, Unset):
            largest_step = UNSET
        else:
            largest_step = self.largest_step

        has_player_support_request: bool | None | Unset
        if isinstance(self.has_player_support_request, Unset):
            has_player_support_request = UNSET
        else:
            has_player_support_request = self.has_player_support_request

        has_session_log: bool | None | Unset
        if isinstance(self.has_session_log, Unset):
            has_session_log = UNSET
        else:
            has_session_log = self.has_session_log

        has_micro_profiler: bool | None | Unset
        if isinstance(self.has_micro_profiler, Unset):
            has_micro_profiler = UNSET
        else:
            has_micro_profiler = self.has_micro_profiler

        has_scene_analysis: bool | None | Unset
        if isinstance(self.has_scene_analysis, Unset):
            has_scene_analysis = UNSET
        else:
            has_scene_analysis = self.has_scene_analysis

        min_fps: dict[str, Any] | None | Unset
        if isinstance(self.min_fps, Unset):
            min_fps = UNSET
        elif isinstance(self.min_fps, NumericRangeFilter):
            min_fps = self.min_fps.to_dict()
        else:
            min_fps = self.min_fps

        client_used_memory_megabytes: dict[str, Any] | None | Unset
        if isinstance(self.client_used_memory_megabytes, Unset):
            client_used_memory_megabytes = UNSET
        elif isinstance(self.client_used_memory_megabytes, NumericRangeFilter):
            client_used_memory_megabytes = self.client_used_memory_megabytes.to_dict()
        else:
            client_used_memory_megabytes = self.client_used_memory_megabytes

        client_device_ram_megabytes: dict[str, Any] | None | Unset
        if isinstance(self.client_device_ram_megabytes, Unset):
            client_device_ram_megabytes = UNSET
        elif isinstance(self.client_device_ram_megabytes, NumericRangeFilter):
            client_device_ram_megabytes = self.client_device_ram_megabytes.to_dict()
        else:
            client_device_ram_megabytes = self.client_device_ram_megabytes

        duration_milliseconds: dict[str, Any] | None | Unset
        if isinstance(self.duration_milliseconds, Unset):
            duration_milliseconds = UNSET
        elif isinstance(self.duration_milliseconds, NumericRangeFilter):
            duration_milliseconds = self.duration_milliseconds.to_dict()
        else:
            duration_milliseconds = self.duration_milliseconds

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if play_session_ids is not UNSET:
            field_dict["playSessionIds"] = play_session_ids
        if place_ids is not UNSET:
            field_dict["placeIds"] = place_ids
        if place_versions is not UNSET:
            field_dict["placeVersions"] = place_versions
        if job_ids is not UNSET:
            field_dict["jobIds"] = job_ids
        if platforms is not UNSET:
            field_dict["platforms"] = platforms
        if operating_systems is not UNSET:
            field_dict["operatingSystems"] = operating_systems
        if exit_reasons is not UNSET:
            field_dict["exitReasons"] = exit_reasons
        if custom_event_names is not UNSET:
            field_dict["customEventNames"] = custom_event_names
        if funnel_name is not UNSET:
            field_dict["funnelName"] = funnel_name
        if largest_step is not UNSET:
            field_dict["largestStep"] = largest_step
        if has_player_support_request is not UNSET:
            field_dict["hasPlayerSupportRequest"] = has_player_support_request
        if has_session_log is not UNSET:
            field_dict["hasSessionLog"] = has_session_log
        if has_micro_profiler is not UNSET:
            field_dict["hasMicroProfiler"] = has_micro_profiler
        if has_scene_analysis is not UNSET:
            field_dict["hasSceneAnalysis"] = has_scene_analysis
        if min_fps is not UNSET:
            field_dict["minFps"] = min_fps
        if client_used_memory_megabytes is not UNSET:
            field_dict["clientUsedMemoryMegabytes"] = client_used_memory_megabytes
        if client_device_ram_megabytes is not UNSET:
            field_dict["clientDeviceRamMegabytes"] = client_device_ram_megabytes
        if duration_milliseconds is not UNSET:
            field_dict["durationMilliseconds"] = duration_milliseconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.numeric_range_filter import NumericRangeFilter  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_start_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_time_type_0 = datetime.datetime.fromisoformat(data)

                return start_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_time = _parse_start_time(d.pop("startTime", UNSET))

        def _parse_end_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_time_type_0 = datetime.datetime.fromisoformat(data)

                return end_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        end_time = _parse_end_time(d.pop("endTime", UNSET))

        def _parse_play_session_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                play_session_ids_type_0 = cast(list[str], data)

                return play_session_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        play_session_ids = _parse_play_session_ids(d.pop("playSessionIds", UNSET))

        def _parse_place_ids(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                place_ids_type_0 = cast(list[int], data)

                return place_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        place_ids = _parse_place_ids(d.pop("placeIds", UNSET))

        def _parse_place_versions(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                place_versions_type_0 = cast(list[int], data)

                return place_versions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        place_versions = _parse_place_versions(d.pop("placeVersions", UNSET))

        def _parse_job_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                job_ids_type_0 = cast(list[str], data)

                return job_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        job_ids = _parse_job_ids(d.pop("jobIds", UNSET))

        def _parse_platforms(data: object) -> list[Platform] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                platforms_type_0 = []
                _platforms_type_0 = data
                for platforms_type_0_item_data in _platforms_type_0:
                    platforms_type_0_item = Platform(platforms_type_0_item_data)

                    platforms_type_0.append(platforms_type_0_item)

                return platforms_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Platform] | None | Unset, data)

        platforms = _parse_platforms(d.pop("platforms", UNSET))

        def _parse_operating_systems(data: object) -> list[OperatingSystem] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                operating_systems_type_0 = []
                _operating_systems_type_0 = data
                for operating_systems_type_0_item_data in _operating_systems_type_0:
                    operating_systems_type_0_item = OperatingSystem(operating_systems_type_0_item_data)

                    operating_systems_type_0.append(operating_systems_type_0_item)

                return operating_systems_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OperatingSystem] | None | Unset, data)

        operating_systems = _parse_operating_systems(d.pop("operatingSystems", UNSET))

        def _parse_exit_reasons(data: object) -> list[ExitReason] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exit_reasons_type_0 = []
                _exit_reasons_type_0 = data
                for exit_reasons_type_0_item_data in _exit_reasons_type_0:
                    exit_reasons_type_0_item = ExitReason(exit_reasons_type_0_item_data)

                    exit_reasons_type_0.append(exit_reasons_type_0_item)

                return exit_reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ExitReason] | None | Unset, data)

        exit_reasons = _parse_exit_reasons(d.pop("exitReasons", UNSET))

        def _parse_custom_event_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                custom_event_names_type_0 = cast(list[str], data)

                return custom_event_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        custom_event_names = _parse_custom_event_names(d.pop("customEventNames", UNSET))

        def _parse_funnel_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        funnel_name = _parse_funnel_name(d.pop("funnelName", UNSET))

        def _parse_largest_step(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        largest_step = _parse_largest_step(d.pop("largestStep", UNSET))

        def _parse_has_player_support_request(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_player_support_request = _parse_has_player_support_request(d.pop("hasPlayerSupportRequest", UNSET))

        def _parse_has_session_log(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_session_log = _parse_has_session_log(d.pop("hasSessionLog", UNSET))

        def _parse_has_micro_profiler(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_micro_profiler = _parse_has_micro_profiler(d.pop("hasMicroProfiler", UNSET))

        def _parse_has_scene_analysis(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_scene_analysis = _parse_has_scene_analysis(d.pop("hasSceneAnalysis", UNSET))

        def _parse_min_fps(data: object) -> None | NumericRangeFilter | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                min_fps_type_1 = NumericRangeFilter.from_dict(data)

                return min_fps_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumericRangeFilter | Unset, data)

        min_fps = _parse_min_fps(d.pop("minFps", UNSET))

        def _parse_client_used_memory_megabytes(data: object) -> None | NumericRangeFilter | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                client_used_memory_megabytes_type_1 = NumericRangeFilter.from_dict(data)

                return client_used_memory_megabytes_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumericRangeFilter | Unset, data)

        client_used_memory_megabytes = _parse_client_used_memory_megabytes(d.pop("clientUsedMemoryMegabytes", UNSET))

        def _parse_client_device_ram_megabytes(data: object) -> None | NumericRangeFilter | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                client_device_ram_megabytes_type_1 = NumericRangeFilter.from_dict(data)

                return client_device_ram_megabytes_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumericRangeFilter | Unset, data)

        client_device_ram_megabytes = _parse_client_device_ram_megabytes(d.pop("clientDeviceRamMegabytes", UNSET))

        def _parse_duration_milliseconds(data: object) -> None | NumericRangeFilter | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                duration_milliseconds_type_1 = NumericRangeFilter.from_dict(data)

                return duration_milliseconds_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NumericRangeFilter | Unset, data)

        duration_milliseconds = _parse_duration_milliseconds(d.pop("durationMilliseconds", UNSET))

        play_session_query_request = cls(
            start_time=start_time,
            end_time=end_time,
            play_session_ids=play_session_ids,
            place_ids=place_ids,
            place_versions=place_versions,
            job_ids=job_ids,
            platforms=platforms,
            operating_systems=operating_systems,
            exit_reasons=exit_reasons,
            custom_event_names=custom_event_names,
            funnel_name=funnel_name,
            largest_step=largest_step,
            has_player_support_request=has_player_support_request,
            has_session_log=has_session_log,
            has_micro_profiler=has_micro_profiler,
            has_scene_analysis=has_scene_analysis,
            min_fps=min_fps,
            client_used_memory_megabytes=client_used_memory_megabytes,
            client_device_ram_megabytes=client_device_ram_megabytes,
            duration_milliseconds=duration_milliseconds,
        )

        return play_session_query_request
