from enum import StrEnum


class RunContextType(StrEnum):
    CLIENT = "Client"
    LEGACY = "Legacy"
    PLUGIN = "Plugin"
    SERVER = "Server"

    def __str__(self) -> str:
        return str(self.value)
