from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.asset_config_metadata_model import AssetConfigMetadataModel
    from ..models.open_use_model import OpenUseModel
    from ..models.pricing_model import PricingModel
    from ..models.publishing_model import PublishingModel
    from ..models.quota_model import QuotaModel
    from ..models.roles_model import RolesModel
    from ..models.seller_onboarding_model import SellerOnboardingModel
    from ..models.verification_model import VerificationModel


T = TypeVar("T", bound="MarketplacePublishingRequirementsApiGetRequirementsResponse")


@_attrs_define
class MarketplacePublishingRequirementsApiGetRequirementsResponse:
    """
    Attributes:
        publishing (None | PublishingModel | Unset): Fields related to publishing
        verification (None | Unset | VerificationModel): Fields related to verification
        seller_onboarding (None | SellerOnboardingModel | Unset): Fields related to seller onboarding requirements
        pricing (None | PricingModel | Unset): Fields related to pricing requirements
        open_use (None | OpenUseModel | Unset): Fields related to open use requirements
        roles (None | RolesModel | Unset): Fields related to special Creator Store roles that the user may have
        asset_config_metadata (AssetConfigMetadataModel | None | Unset): Fields related to asset config metadata
            requirements (e.g. social links)
        quotas (list[QuotaModel] | None | Unset): A collection of quotas
    """

    publishing: None | PublishingModel | Unset = UNSET
    verification: None | Unset | VerificationModel = UNSET
    seller_onboarding: None | SellerOnboardingModel | Unset = UNSET
    pricing: None | PricingModel | Unset = UNSET
    open_use: None | OpenUseModel | Unset = UNSET
    roles: None | RolesModel | Unset = UNSET
    asset_config_metadata: AssetConfigMetadataModel | None | Unset = UNSET
    quotas: list[QuotaModel] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.asset_config_metadata_model import AssetConfigMetadataModel  # noqa: PLC0415
        from ..models.open_use_model import OpenUseModel  # noqa: PLC0415
        from ..models.pricing_model import PricingModel  # noqa: PLC0415
        from ..models.publishing_model import PublishingModel  # noqa: PLC0415
        from ..models.roles_model import RolesModel  # noqa: PLC0415
        from ..models.seller_onboarding_model import SellerOnboardingModel  # noqa: PLC0415
        from ..models.verification_model import VerificationModel  # noqa: PLC0415

        publishing: dict[str, Any] | None | Unset
        if isinstance(self.publishing, Unset):
            publishing = UNSET
        elif isinstance(self.publishing, PublishingModel):
            publishing = self.publishing.to_dict()
        else:
            publishing = self.publishing

        verification: dict[str, Any] | None | Unset
        if isinstance(self.verification, Unset):
            verification = UNSET
        elif isinstance(self.verification, VerificationModel):
            verification = self.verification.to_dict()
        else:
            verification = self.verification

        seller_onboarding: dict[str, Any] | None | Unset
        if isinstance(self.seller_onboarding, Unset):
            seller_onboarding = UNSET
        elif isinstance(self.seller_onboarding, SellerOnboardingModel):
            seller_onboarding = self.seller_onboarding.to_dict()
        else:
            seller_onboarding = self.seller_onboarding

        pricing: dict[str, Any] | None | Unset
        if isinstance(self.pricing, Unset):
            pricing = UNSET
        elif isinstance(self.pricing, PricingModel):
            pricing = self.pricing.to_dict()
        else:
            pricing = self.pricing

        open_use: dict[str, Any] | None | Unset
        if isinstance(self.open_use, Unset):
            open_use = UNSET
        elif isinstance(self.open_use, OpenUseModel):
            open_use = self.open_use.to_dict()
        else:
            open_use = self.open_use

        roles: dict[str, Any] | None | Unset
        if isinstance(self.roles, Unset):
            roles = UNSET
        elif isinstance(self.roles, RolesModel):
            roles = self.roles.to_dict()
        else:
            roles = self.roles

        asset_config_metadata: dict[str, Any] | None | Unset
        if isinstance(self.asset_config_metadata, Unset):
            asset_config_metadata = UNSET
        elif isinstance(self.asset_config_metadata, AssetConfigMetadataModel):
            asset_config_metadata = self.asset_config_metadata.to_dict()
        else:
            asset_config_metadata = self.asset_config_metadata

        quotas: list[dict[str, Any]] | None | Unset
        if isinstance(self.quotas, Unset):
            quotas = UNSET
        elif isinstance(self.quotas, list):
            quotas = []
            for quotas_type_0_item_data in self.quotas:
                quotas_type_0_item = quotas_type_0_item_data.to_dict()
                quotas.append(quotas_type_0_item)

        else:
            quotas = self.quotas

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if publishing is not UNSET:
            field_dict["publishing"] = publishing
        if verification is not UNSET:
            field_dict["verification"] = verification
        if seller_onboarding is not UNSET:
            field_dict["sellerOnboarding"] = seller_onboarding
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if open_use is not UNSET:
            field_dict["openUse"] = open_use
        if roles is not UNSET:
            field_dict["roles"] = roles
        if asset_config_metadata is not UNSET:
            field_dict["assetConfigMetadata"] = asset_config_metadata
        if quotas is not UNSET:
            field_dict["quotas"] = quotas

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.asset_config_metadata_model import AssetConfigMetadataModel  # noqa: PLC0415
        from ..models.open_use_model import OpenUseModel  # noqa: PLC0415
        from ..models.pricing_model import PricingModel  # noqa: PLC0415
        from ..models.publishing_model import PublishingModel  # noqa: PLC0415
        from ..models.quota_model import QuotaModel  # noqa: PLC0415
        from ..models.roles_model import RolesModel  # noqa: PLC0415
        from ..models.seller_onboarding_model import SellerOnboardingModel  # noqa: PLC0415
        from ..models.verification_model import VerificationModel  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_publishing(data: object) -> None | PublishingModel | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                publishing_type_1 = PublishingModel.from_dict(data)

                return publishing_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PublishingModel | Unset, data)

        publishing = _parse_publishing(d.pop("publishing", UNSET))

        def _parse_verification(data: object) -> None | Unset | VerificationModel:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                verification_type_1 = VerificationModel.from_dict(data)

                return verification_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | VerificationModel, data)

        verification = _parse_verification(d.pop("verification", UNSET))

        def _parse_seller_onboarding(data: object) -> None | SellerOnboardingModel | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                seller_onboarding_type_1 = SellerOnboardingModel.from_dict(data)

                return seller_onboarding_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SellerOnboardingModel | Unset, data)

        seller_onboarding = _parse_seller_onboarding(d.pop("sellerOnboarding", UNSET))

        def _parse_pricing(data: object) -> None | PricingModel | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pricing_type_1 = PricingModel.from_dict(data)

                return pricing_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PricingModel | Unset, data)

        pricing = _parse_pricing(d.pop("pricing", UNSET))

        def _parse_open_use(data: object) -> None | OpenUseModel | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                open_use_type_1 = OpenUseModel.from_dict(data)

                return open_use_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OpenUseModel | Unset, data)

        open_use = _parse_open_use(d.pop("openUse", UNSET))

        def _parse_roles(data: object) -> None | RolesModel | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                roles_type_1 = RolesModel.from_dict(data)

                return roles_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RolesModel | Unset, data)

        roles = _parse_roles(d.pop("roles", UNSET))

        def _parse_asset_config_metadata(data: object) -> AssetConfigMetadataModel | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                asset_config_metadata_type_1 = AssetConfigMetadataModel.from_dict(data)

                return asset_config_metadata_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AssetConfigMetadataModel | None | Unset, data)

        asset_config_metadata = _parse_asset_config_metadata(d.pop("assetConfigMetadata", UNSET))

        def _parse_quotas(data: object) -> list[QuotaModel] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                quotas_type_0 = []
                _quotas_type_0 = data
                for quotas_type_0_item_data in _quotas_type_0:
                    quotas_type_0_item = QuotaModel.from_dict(quotas_type_0_item_data)

                    quotas_type_0.append(quotas_type_0_item)

                return quotas_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QuotaModel] | None | Unset, data)

        quotas = _parse_quotas(d.pop("quotas", UNSET))

        marketplace_publishing_requirements_api_get_requirements_response = cls(
            publishing=publishing,
            verification=verification,
            seller_onboarding=seller_onboarding,
            pricing=pricing,
            open_use=open_use,
            roles=roles,
            asset_config_metadata=asset_config_metadata,
            quotas=quotas,
        )

        return marketplace_publishing_requirements_api_get_requirements_response
