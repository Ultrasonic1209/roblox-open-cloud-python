from enum import StrEnum


class LookType(StrEnum):
    AVATAR = "Avatar"
    AVATARMOMENT = "AvatarMoment"
    INVALID = "Invalid"
    MAKEUP = "Makeup"
    OUTFIT = "Outfit"

    def __str__(self) -> str:
        return str(self.value)
