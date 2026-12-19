from enum import IntEnum


class ReasonType(IntEnum):
    INVALID = 0
    UNTRANSLATED = 1
    INACCURATE = 2
    SPELLING_OR_GRAMMAR = 3
    INAPPROPRIATE = 4
    IMAGE_QUALITY = 5

    def __str__(self) -> str:
        return str(self.value)
