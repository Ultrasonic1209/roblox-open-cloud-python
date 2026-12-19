from enum import StrEnum


class ContentType(StrEnum):
    FORMURLENCODED = "FormUrlEncoded"
    INVALID = "Invalid"
    JSON = "Json"

    def __str__(self) -> str:
        return str(self.value)
