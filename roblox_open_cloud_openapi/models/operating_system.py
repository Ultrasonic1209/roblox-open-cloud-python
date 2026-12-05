from enum import StrEnum


class OperatingSystem(StrEnum):
    ANDROID = "Android"
    IOS = "iOS"
    OSX = "OSX"
    PLAYSTATION = "PlayStation"
    UNKNOWN = "Unknown"
    WINDOWS = "Windows"
    XBOX = "Xbox"

    def __str__(self) -> str:
        return str(self.value)
