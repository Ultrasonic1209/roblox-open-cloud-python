from enum import StrEnum


class ChannelId(StrEnum):
    EXPERIENCEDISCOVERYPAGE = "ExperienceDiscoveryPage"
    INVALID = "Invalid"

    def __str__(self) -> str:
        return str(self.value)
