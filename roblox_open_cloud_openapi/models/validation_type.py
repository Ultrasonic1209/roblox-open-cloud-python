from enum import StrEnum


class ValidationType(StrEnum):
    DEFAULT = "default"
    FILTERUNSUPPORTEDTYPES = "filterUnsupportedTypes"

    def __str__(self) -> str:
        return str(self.value)
