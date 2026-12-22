from enum import StrEnum


class AllowlistTypeEnum(StrEnum):
    TEMPORARYEXPEDITEDFEEBYPASS = "TemporaryExpeditedFeeBypass"
    UNIVERSEBYPASS = "UniverseBypass"

    def __str__(self) -> str:
        return str(self.value)
