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
    from ..models.funnel_progress import FunnelProgress


T = TypeVar("T", bound="PlaySession")


@_attrs_define
class PlaySession:
    """A single play session. The response does not include the player.

    Attributes:
        play_session_id (str | Unset): Unique id of the play session.
        first_play_session_id (None | str | Unset): Identifier of the first session in the same chain of sessions.
            Omitted when it was not recorded.
        universe_id (str | Unset): Universe the session belongs to.
        place_id (str | Unset): Place the session was played in. `-1` is a place created while the experience is
            running.
        place_name (None | str | Unset): Name of the place the session was played in. Null when no name is available,
            and
            `InGameCreated` for a place created while the experience is running.
        place_version (int | None | Unset): Version of the place the session was played in.
        job_id (str | Unset): Identifier of the game server job the session was connected to.
        platform (None | Platform | Unset): Platform of the client device. Null when the session has no platform, or one
            other than
            Phone, Tablet, Computer, Console, VR, TV, or Web.
        os (None | OperatingSystem | Unset): Operating system of the client device. Null when the session has no
            operating system, or
            one other than Unknown, Android, iOS, Windows, OSX, Xbox, or PlayStation.
        client_roblox_version (None | str | Unset): Roblox client version the session ran on.
        exit_reason (ExitReason | None | Unset): How the session ended: Crashed, Ended, or Active. Null when the session
            has no exit reason,
            or one outside those values.
        is_active_session (bool | None | Unset): Whether the session was still running when it was last recorded.
        started_time (datetime.datetime | Unset): When the session started.
        stopped_time (datetime.datetime | None | Unset): When the session stopped. Unset while the session is active.
        duration_milliseconds (int | None | Unset): How long the session lasted, in milliseconds. For a session that is
            still running, this is
            how long it has been running when the query is answered.
        min_fps (float | None | Unset): Lowest frame rate observed during the session.
        min_fps_time (datetime.datetime | None | Unset): When
            UniverseSessionMetadataService.PlaySessions.PlaySession.MinFps was observed.
        client_used_memory_megabytes (int | None | Unset): Peak client memory usage observed during the session, in
            megabytes.
        client_used_memory_percentage (float | None | Unset): Peak client memory usage as a percentage of
            UniverseSessionMetadataService.PlaySessions.PlaySession.ClientDeviceRamMegabytes.
        client_used_memory_time (datetime.datetime | None | Unset): When
            UniverseSessionMetadataService.PlaySessions.PlaySession.ClientUsedMemoryMegabytes was observed.
        client_device_ram_megabytes (int | None | Unset): Total RAM of the client device, in megabytes.
        custom_event_names (list[str] | None | Unset): Custom event names attached to the session.
        funnel_progresses (list[FunnelProgress] | None | Unset): Largest step reached for each funnel on the session.
            UniverseSessionMetadataService.PlaySessions.FunnelProgress.FunnelName
            and UniverseSessionMetadataService.PlaySessions.FunnelProgress.Step are always set.
            UniverseSessionMetadataService.PlaySessions.FunnelProgress.StepName
            is null when that step was stored without a name.
        player_support_request_ids (list[str] | None | Unset): Identifiers of player support requests filed during the
            session, in the form a creator uses
            to open the request. A request that cannot be shown for this universe is omitted. The
            contents of the request are not returned.
        has_session_log (bool | Unset): Whether the session has a session log. The log itself is not returned. False
            when the
            session has no log.
        has_micro_profiler (bool | Unset): Whether the session has a MicroProfiler capture. The capture itself is not
            returned.
            False when the session has none.
        has_scene_analysis (bool | Unset): Whether the session has a Scene Analysis capture. The capture itself is not
            returned.
            False when the session has none.
    """

    play_session_id: str | Unset = UNSET
    first_play_session_id: None | str | Unset = UNSET
    universe_id: str | Unset = UNSET
    place_id: str | Unset = UNSET
    place_name: None | str | Unset = UNSET
    place_version: int | None | Unset = UNSET
    job_id: str | Unset = UNSET
    platform: None | Platform | Unset = UNSET
    os: None | OperatingSystem | Unset = UNSET
    client_roblox_version: None | str | Unset = UNSET
    exit_reason: ExitReason | None | Unset = UNSET
    is_active_session: bool | None | Unset = UNSET
    started_time: datetime.datetime | Unset = UNSET
    stopped_time: datetime.datetime | None | Unset = UNSET
    duration_milliseconds: int | None | Unset = UNSET
    min_fps: float | None | Unset = UNSET
    min_fps_time: datetime.datetime | None | Unset = UNSET
    client_used_memory_megabytes: int | None | Unset = UNSET
    client_used_memory_percentage: float | None | Unset = UNSET
    client_used_memory_time: datetime.datetime | None | Unset = UNSET
    client_device_ram_megabytes: int | None | Unset = UNSET
    custom_event_names: list[str] | None | Unset = UNSET
    funnel_progresses: list[FunnelProgress] | None | Unset = UNSET
    player_support_request_ids: list[str] | None | Unset = UNSET
    has_session_log: bool | Unset = UNSET
    has_micro_profiler: bool | Unset = UNSET
    has_scene_analysis: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        play_session_id = self.play_session_id

        first_play_session_id: None | str | Unset
        if isinstance(self.first_play_session_id, Unset):
            first_play_session_id = UNSET
        else:
            first_play_session_id = self.first_play_session_id

        universe_id = self.universe_id

        place_id = self.place_id

        place_name: None | str | Unset
        if isinstance(self.place_name, Unset):
            place_name = UNSET
        else:
            place_name = self.place_name

        place_version: int | None | Unset
        if isinstance(self.place_version, Unset):
            place_version = UNSET
        else:
            place_version = self.place_version

        job_id = self.job_id

        platform: None | str | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        elif isinstance(self.platform, Platform):
            platform = self.platform.value
        else:
            platform = self.platform

        os: None | str | Unset
        if isinstance(self.os, Unset):
            os = UNSET
        elif isinstance(self.os, OperatingSystem):
            os = self.os.value
        else:
            os = self.os

        client_roblox_version: None | str | Unset
        if isinstance(self.client_roblox_version, Unset):
            client_roblox_version = UNSET
        else:
            client_roblox_version = self.client_roblox_version

        exit_reason: None | str | Unset
        if isinstance(self.exit_reason, Unset):
            exit_reason = UNSET
        elif isinstance(self.exit_reason, ExitReason):
            exit_reason = self.exit_reason.value
        else:
            exit_reason = self.exit_reason

        is_active_session: bool | None | Unset
        if isinstance(self.is_active_session, Unset):
            is_active_session = UNSET
        else:
            is_active_session = self.is_active_session

        started_time: str | Unset = UNSET
        if not isinstance(self.started_time, Unset):
            started_time = self.started_time.isoformat()

        stopped_time: None | str | Unset
        if isinstance(self.stopped_time, Unset):
            stopped_time = UNSET
        elif isinstance(self.stopped_time, datetime.datetime):
            stopped_time = self.stopped_time.isoformat()
        else:
            stopped_time = self.stopped_time

        duration_milliseconds: int | None | Unset
        if isinstance(self.duration_milliseconds, Unset):
            duration_milliseconds = UNSET
        else:
            duration_milliseconds = self.duration_milliseconds

        min_fps: float | None | Unset
        if isinstance(self.min_fps, Unset):
            min_fps = UNSET
        else:
            min_fps = self.min_fps

        min_fps_time: None | str | Unset
        if isinstance(self.min_fps_time, Unset):
            min_fps_time = UNSET
        elif isinstance(self.min_fps_time, datetime.datetime):
            min_fps_time = self.min_fps_time.isoformat()
        else:
            min_fps_time = self.min_fps_time

        client_used_memory_megabytes: int | None | Unset
        if isinstance(self.client_used_memory_megabytes, Unset):
            client_used_memory_megabytes = UNSET
        else:
            client_used_memory_megabytes = self.client_used_memory_megabytes

        client_used_memory_percentage: float | None | Unset
        if isinstance(self.client_used_memory_percentage, Unset):
            client_used_memory_percentage = UNSET
        else:
            client_used_memory_percentage = self.client_used_memory_percentage

        client_used_memory_time: None | str | Unset
        if isinstance(self.client_used_memory_time, Unset):
            client_used_memory_time = UNSET
        elif isinstance(self.client_used_memory_time, datetime.datetime):
            client_used_memory_time = self.client_used_memory_time.isoformat()
        else:
            client_used_memory_time = self.client_used_memory_time

        client_device_ram_megabytes: int | None | Unset
        if isinstance(self.client_device_ram_megabytes, Unset):
            client_device_ram_megabytes = UNSET
        else:
            client_device_ram_megabytes = self.client_device_ram_megabytes

        custom_event_names: list[str] | None | Unset
        if isinstance(self.custom_event_names, Unset):
            custom_event_names = UNSET
        elif isinstance(self.custom_event_names, list):
            custom_event_names = self.custom_event_names

        else:
            custom_event_names = self.custom_event_names

        funnel_progresses: list[dict[str, Any]] | None | Unset
        if isinstance(self.funnel_progresses, Unset):
            funnel_progresses = UNSET
        elif isinstance(self.funnel_progresses, list):
            funnel_progresses = []
            for funnel_progresses_type_0_item_data in self.funnel_progresses:
                funnel_progresses_type_0_item = funnel_progresses_type_0_item_data.to_dict()
                funnel_progresses.append(funnel_progresses_type_0_item)

        else:
            funnel_progresses = self.funnel_progresses

        player_support_request_ids: list[str] | None | Unset
        if isinstance(self.player_support_request_ids, Unset):
            player_support_request_ids = UNSET
        elif isinstance(self.player_support_request_ids, list):
            player_support_request_ids = self.player_support_request_ids

        else:
            player_support_request_ids = self.player_support_request_ids

        has_session_log = self.has_session_log

        has_micro_profiler = self.has_micro_profiler

        has_scene_analysis = self.has_scene_analysis

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if play_session_id is not UNSET:
            field_dict["playSessionId"] = play_session_id
        if first_play_session_id is not UNSET:
            field_dict["firstPlaySessionId"] = first_play_session_id
        if universe_id is not UNSET:
            field_dict["universeId"] = universe_id
        if place_id is not UNSET:
            field_dict["placeId"] = place_id
        if place_name is not UNSET:
            field_dict["placeName"] = place_name
        if place_version is not UNSET:
            field_dict["placeVersion"] = place_version
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if platform is not UNSET:
            field_dict["platform"] = platform
        if os is not UNSET:
            field_dict["os"] = os
        if client_roblox_version is not UNSET:
            field_dict["clientRobloxVersion"] = client_roblox_version
        if exit_reason is not UNSET:
            field_dict["exitReason"] = exit_reason
        if is_active_session is not UNSET:
            field_dict["isActiveSession"] = is_active_session
        if started_time is not UNSET:
            field_dict["startedTime"] = started_time
        if stopped_time is not UNSET:
            field_dict["stoppedTime"] = stopped_time
        if duration_milliseconds is not UNSET:
            field_dict["durationMilliseconds"] = duration_milliseconds
        if min_fps is not UNSET:
            field_dict["minFps"] = min_fps
        if min_fps_time is not UNSET:
            field_dict["minFpsTime"] = min_fps_time
        if client_used_memory_megabytes is not UNSET:
            field_dict["clientUsedMemoryMegabytes"] = client_used_memory_megabytes
        if client_used_memory_percentage is not UNSET:
            field_dict["clientUsedMemoryPercentage"] = client_used_memory_percentage
        if client_used_memory_time is not UNSET:
            field_dict["clientUsedMemoryTime"] = client_used_memory_time
        if client_device_ram_megabytes is not UNSET:
            field_dict["clientDeviceRamMegabytes"] = client_device_ram_megabytes
        if custom_event_names is not UNSET:
            field_dict["customEventNames"] = custom_event_names
        if funnel_progresses is not UNSET:
            field_dict["funnelProgresses"] = funnel_progresses
        if player_support_request_ids is not UNSET:
            field_dict["playerSupportRequestIds"] = player_support_request_ids
        if has_session_log is not UNSET:
            field_dict["hasSessionLog"] = has_session_log
        if has_micro_profiler is not UNSET:
            field_dict["hasMicroProfiler"] = has_micro_profiler
        if has_scene_analysis is not UNSET:
            field_dict["hasSceneAnalysis"] = has_scene_analysis

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.funnel_progress import FunnelProgress  # noqa: PLC0415

        d = dict(src_dict)
        play_session_id = d.pop("playSessionId", UNSET)

        def _parse_first_play_session_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        first_play_session_id = _parse_first_play_session_id(d.pop("firstPlaySessionId", UNSET))

        universe_id = d.pop("universeId", UNSET)

        place_id = d.pop("placeId", UNSET)

        def _parse_place_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        place_name = _parse_place_name(d.pop("placeName", UNSET))

        def _parse_place_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        place_version = _parse_place_version(d.pop("placeVersion", UNSET))

        job_id = d.pop("jobId", UNSET)

        def _parse_platform(data: object) -> None | Platform | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                platform_type_1 = Platform(data)

                return platform_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Platform | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))

        def _parse_os(data: object) -> None | OperatingSystem | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                os_type_1 = OperatingSystem(data)

                return os_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OperatingSystem | Unset, data)

        os = _parse_os(d.pop("os", UNSET))

        def _parse_client_roblox_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_roblox_version = _parse_client_roblox_version(d.pop("clientRobloxVersion", UNSET))

        def _parse_exit_reason(data: object) -> ExitReason | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                exit_reason_type_1 = ExitReason(data)

                return exit_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ExitReason | None | Unset, data)

        exit_reason = _parse_exit_reason(d.pop("exitReason", UNSET))

        def _parse_is_active_session(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active_session = _parse_is_active_session(d.pop("isActiveSession", UNSET))

        _started_time = d.pop("startedTime", UNSET)
        started_time: datetime.datetime | Unset
        if isinstance(_started_time, Unset):
            started_time = UNSET
        else:
            started_time = datetime.datetime.fromisoformat(_started_time)

        def _parse_stopped_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stopped_time_type_0 = datetime.datetime.fromisoformat(data)

                return stopped_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        stopped_time = _parse_stopped_time(d.pop("stoppedTime", UNSET))

        def _parse_duration_milliseconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_milliseconds = _parse_duration_milliseconds(d.pop("durationMilliseconds", UNSET))

        def _parse_min_fps(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_fps = _parse_min_fps(d.pop("minFps", UNSET))

        def _parse_min_fps_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                min_fps_time_type_0 = datetime.datetime.fromisoformat(data)

                return min_fps_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        min_fps_time = _parse_min_fps_time(d.pop("minFpsTime", UNSET))

        def _parse_client_used_memory_megabytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client_used_memory_megabytes = _parse_client_used_memory_megabytes(d.pop("clientUsedMemoryMegabytes", UNSET))

        def _parse_client_used_memory_percentage(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        client_used_memory_percentage = _parse_client_used_memory_percentage(d.pop("clientUsedMemoryPercentage", UNSET))

        def _parse_client_used_memory_time(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                client_used_memory_time_type_0 = datetime.datetime.fromisoformat(data)

                return client_used_memory_time_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        client_used_memory_time = _parse_client_used_memory_time(d.pop("clientUsedMemoryTime", UNSET))

        def _parse_client_device_ram_megabytes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        client_device_ram_megabytes = _parse_client_device_ram_megabytes(d.pop("clientDeviceRamMegabytes", UNSET))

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

        def _parse_funnel_progresses(data: object) -> list[FunnelProgress] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                funnel_progresses_type_0 = []
                _funnel_progresses_type_0 = data
                for funnel_progresses_type_0_item_data in _funnel_progresses_type_0:
                    funnel_progresses_type_0_item = FunnelProgress.from_dict(funnel_progresses_type_0_item_data)

                    funnel_progresses_type_0.append(funnel_progresses_type_0_item)

                return funnel_progresses_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FunnelProgress] | None | Unset, data)

        funnel_progresses = _parse_funnel_progresses(d.pop("funnelProgresses", UNSET))

        def _parse_player_support_request_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                player_support_request_ids_type_0 = cast(list[str], data)

                return player_support_request_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        player_support_request_ids = _parse_player_support_request_ids(d.pop("playerSupportRequestIds", UNSET))

        has_session_log = d.pop("hasSessionLog", UNSET)

        has_micro_profiler = d.pop("hasMicroProfiler", UNSET)

        has_scene_analysis = d.pop("hasSceneAnalysis", UNSET)

        play_session = cls(
            play_session_id=play_session_id,
            first_play_session_id=first_play_session_id,
            universe_id=universe_id,
            place_id=place_id,
            place_name=place_name,
            place_version=place_version,
            job_id=job_id,
            platform=platform,
            os=os,
            client_roblox_version=client_roblox_version,
            exit_reason=exit_reason,
            is_active_session=is_active_session,
            started_time=started_time,
            stopped_time=stopped_time,
            duration_milliseconds=duration_milliseconds,
            min_fps=min_fps,
            min_fps_time=min_fps_time,
            client_used_memory_megabytes=client_used_memory_megabytes,
            client_used_memory_percentage=client_used_memory_percentage,
            client_used_memory_time=client_used_memory_time,
            client_device_ram_megabytes=client_device_ram_megabytes,
            custom_event_names=custom_event_names,
            funnel_progresses=funnel_progresses,
            player_support_request_ids=player_support_request_ids,
            has_session_log=has_session_log,
            has_micro_profiler=has_micro_profiler,
            has_scene_analysis=has_scene_analysis,
        )

        return play_session
