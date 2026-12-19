from enum import IntEnum


class ServiceSourceType(IntEnum):
    INVALID = 0
    IN_GAME_TRANSLATIONS = 1
    IN_GAME_TRANSLATIONS_NO_ENTRY_ID = 2
    IN_GAME_UNIVERSE_AND_IMAGE_ASSET = 3

    def __str__(self) -> str:
        return str(self.value)
