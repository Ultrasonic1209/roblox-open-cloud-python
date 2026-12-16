from enum import StrEnum


class ChangelogSource(StrEnum):
    DEVFORUM = "DevForum"
    DIRECT = "Direct"

    def __str__(self) -> str:
        return str(self.value)
