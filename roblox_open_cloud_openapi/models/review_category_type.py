from enum import StrEnum


class ReviewCategoryType(StrEnum):
    DOWNVOTE = "Downvote"
    INEXPERIENCE = "InExperience"
    UNDEFINED = "Undefined"
    UPVOTE = "Upvote"

    def __str__(self) -> str:
        return str(self.value)
