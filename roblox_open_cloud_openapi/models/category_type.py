from enum import IntEnum


class CategoryType(IntEnum):
    AUDIO = 3
    MODEL = 10
    DECAL = 13
    ANIMATION = 24
    PLUGIN = 38
    MESH_PART = 40
    VIDEO = 62
    FONT_FAMILY = 73
    MUSIC = 300
    SOUND_EFFECT = 301
    UNKNOWN_AUDIO = 302
    PACKAGE = 1001
    SHARED_PACKAGE = 1002

    def __str__(self) -> str:
        return str(self.value)
