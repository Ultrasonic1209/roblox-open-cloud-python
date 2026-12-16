from enum import StrEnum


class TextToImagePublicErrorCode(StrEnum):
    ACCOUNTINGFAILED = "AccountingFailed"
    ACCOUNTINGUSERHASNOBUDGET = "AccountingUserHasNoBudget"
    BADMIMETYPE = "BadMimeType"
    BADREQUESTPARAMSOUTOFRANGE = "BadRequestParamsOutOfRange"
    BADUPLOADSAMPLES = "BadUploadSamples"
    GENERATIONNOTENABLED = "GenerationNotEnabled"
    IMAGEFILTERED = "ImageFiltered"
    IMAGEMODERATION = "ImageModeration"
    INTERNALCONFIGURATION = "InternalConfiguration"
    MAPGENERATIONFAILED = "MapGenerationFailed"
    NOTAUTHENTICATED = "NotAuthenticated"
    OPERATIONDOESNOTEXIST = "OperationDoesNotExist"
    OPERATIONNOTCOMPLETE = "OperationNotComplete"
    QUOTAEXCEEDED = "QuotaExceeded"
    REFILLFAILED = "RefillFailed"
    TEXTFILTERFAILED = "TextFilterFailed"
    TEXTFULLYFILTERED = "TextFullyFiltered"
    TEXTTOIMAGESERVICE = "TextToImageService"
    UNKNOWN = "Unknown"
    UPLOADFAILED = "UploadFailed"

    def __str__(self) -> str:
        return str(self.value)
