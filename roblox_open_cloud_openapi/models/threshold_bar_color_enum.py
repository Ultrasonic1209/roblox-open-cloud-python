from enum import StrEnum


class ThresholdBarColorEnum(StrEnum):
    BLUE = "Blue"
    GREEN = "Green"
    MUTED = "Muted"
    YELLOW = "Yellow"

    def __str__(self) -> str:
        return str(self.value)
