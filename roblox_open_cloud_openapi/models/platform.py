from enum import StrEnum


class Platform(StrEnum):
    COMPUTER = "Computer"
    CONSOLE = "Console"
    PHONE = "Phone"
    TABLET = "Tablet"
    TV = "TV"
    VR = "VR"
    WEB = "Web"

    def __str__(self) -> str:
        return str(self.value)
