from enum import IntEnum


class LanguageOrLocaleOneofCase(IntEnum):
    NONE = 0
    LANGUAGE = 2
    LOCALE = 3

    def __str__(self) -> str:
        return str(self.value)
