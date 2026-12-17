from enum import StrEnum


class CreateGameServerRequestServerType(StrEnum):
    TEAM_CREATE = "TEAM_CREATE"
    TEAM_TEST = "TEAM_TEST"

    def __str__(self) -> str:
        return str(self.value)
