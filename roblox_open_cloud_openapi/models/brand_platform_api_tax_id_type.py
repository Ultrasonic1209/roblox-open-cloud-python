from enum import StrEnum


class BrandPlatformApiTaxIdType(StrEnum):
    CANADIAN_BUSINESS_NUMBER = "canadian_business_number"
    CANADIAN_GST_HST_NUMBER = "canadian_gst_hst_number"
    EUROPEAN_VAT_NUMBER = "european_vat_number"
    INVALID = "invalid"
    MEXICAN_RFC_NUMBER = "mexican_rfc_number"
    UNITED_KINGDOM_VAT_NUMBER = "united_kingdom_vat_number"
    UNITED_STATES_EIN = "united_states_ein"

    def __str__(self) -> str:
        return str(self.value)
