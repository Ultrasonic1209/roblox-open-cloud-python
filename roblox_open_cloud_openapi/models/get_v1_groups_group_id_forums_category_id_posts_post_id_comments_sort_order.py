from enum import StrEnum


class GetV1GroupsGroupIdForumsCategoryIdPostsPostIdCommentsSortOrder(StrEnum):
    ASC = "Asc"
    DESC = "Desc"

    def __str__(self) -> str:
        return str(self.value)
