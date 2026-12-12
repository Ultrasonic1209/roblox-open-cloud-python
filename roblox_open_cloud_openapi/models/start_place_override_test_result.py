from enum import StrEnum


class StartPlaceOverrideTestResult(StrEnum):
    DATASTOREENTRYNOTFOUND = "DataStoreEntryNotFound"
    DATASTOREERROR = "DataStoreError"
    DATASTORENOTFOUND = "DataStoreNotFound"
    FIELDMISSING = "FieldMissing"
    FOUND = "Found"
    INVALID = "Invalid"
    NEWPLAYERPLACE = "NewPlayerPlace"
    NEWPLAYERPLACENOTINEXPERIENCE = "NewPlayerPlaceNotInExperience"
    NEWPLAYERPLACENOTPUBLISHED = "NewPlayerPlaceNotPublished"
    NOOVERRIDECONFIGURED = "NoOverrideConfigured"
    PLACENOTINEXPERIENCE = "PlaceNotInExperience"
    PLACENOTPUBLISHED = "PlaceNotPublished"
    RETURNINGPLAYERNOSAVEDPLACE = "ReturningPlayerNoSavedPlace"
    USERNOTFOUND = "UserNotFound"
    VALUEPARSEFAILURE = "ValueParseFailure"

    def __str__(self) -> str:
        return str(self.value)
