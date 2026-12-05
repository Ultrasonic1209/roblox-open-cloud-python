from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LuauExecutionSessionTaskBinaryInput")


@_attrs_define
class LuauExecutionSessionTaskBinaryInput:
    """Represents a large binary input that can be given to a
    `LuauExecutionSessionTask`.

    Each `LuauExecutionSessionTaskBinaryInput` is associated with a presigned URL
    which can be used to upload an arbitrary object. After uploading the object,
    the path of the `LuauExecutionSessionTaskBinaryInput` can be passed when
    creating a `LuauExecutionSessionTask` to make the object available to the
    task.

    Within the task, the contents of the object are made available within a table
    passed as the first argument to the script, with the key `BinaryInput`. The
    following example demonstrates how to retrieve the data:

    ```
    local taskInput: LuauExecutionTaskInput = ({...})[1]
    local buf: buffer = taskInput.BinaryInput
    ```

    Each `LuauExecutionSessionTaskBinaryInput` is valid for 15 minutes from the
    time of creation. Within that time, if desired, you can use it to create
    multiple tasks for the same universe.

    The uploaded binary object must be no larger than 100 MiB.

        Attributes:
            path (None | str | Unset): The resource path of the luau execution session task binary input.

                Format:
                `universes/{universe_id}/luau-execution-session-task-binary-
                inputs/{luau_execution_session_task_binary_input_id}` Example: universes/123/luau-execution-session-task-binary-
                inputs/123e4567-e89b-12d3-a456-426655440000.
            size (int | Unset): The size of the binary input object to be uploaded.

                The maximum allowed size is 100 MiB.
            upload_uri (None | str | Unset): Upload the binary input object using this URI.
    """

    path: None | str | Unset = UNSET
    size: int | Unset = UNSET
    upload_uri: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path: None | str | Unset
        if isinstance(self.path, Unset):
            path = UNSET
        else:
            path = self.path

        size = self.size

        upload_uri: None | str | Unset
        if isinstance(self.upload_uri, Unset):
            upload_uri = UNSET
        else:
            upload_uri = self.upload_uri

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if path is not UNSET:
            field_dict["path"] = path
        if size is not UNSET:
            field_dict["size"] = size
        if upload_uri is not UNSET:
            field_dict["uploadUri"] = upload_uri

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        path = _parse_path(d.pop("path", UNSET))

        size = d.pop("size", UNSET)

        def _parse_upload_uri(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        upload_uri = _parse_upload_uri(d.pop("uploadUri", UNSET))

        luau_execution_session_task_binary_input = cls(
            path=path,
            size=size,
            upload_uri=upload_uri,
        )

        return luau_execution_session_task_binary_input
