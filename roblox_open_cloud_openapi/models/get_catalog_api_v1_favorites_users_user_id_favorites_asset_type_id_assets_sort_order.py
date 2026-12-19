from enum import StrEnum


class GetCatalogApiV1FavoritesUsersUserIdFavoritesAssetTypeIdAssetsSortOrder(StrEnum):
    ASC = "Asc"
    DESC = "Desc"

    def __str__(self) -> str:
        return str(self.value)
