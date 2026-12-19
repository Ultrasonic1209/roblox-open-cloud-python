from enum import IntEnum


class FeedbackContentType(IntEnum):
    INVALID = 0
    TEXT = 1
    IMAGE = 2

    def __str__(self) -> str:
        return str(self.value)
