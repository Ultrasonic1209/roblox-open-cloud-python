from enum import StrEnum


class AudioType(StrEnum):
    AUDIO_TYPE_INVALID = "AUDIO_TYPE_INVALID"
    AUDIO_TYPE_MUSIC = "AUDIO_TYPE_MUSIC"
    AUDIO_TYPE_SFX = "AUDIO_TYPE_SFX"

    def __str__(self) -> str:
        return str(self.value)
