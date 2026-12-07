from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.service_update_severity import ServiceUpdateSeverityOrStr
from .enums.service_update_status_service_update import ServiceUpdateStatusServiceUpdateOrStr
from .enums.service_update_type import ServiceUpdateTypeOrStr


class ServiceUpdate(SdkBaseModel):
    service_update_name: Optional[str] = Field(default=UNSET, alias="ServiceUpdateName")
    """The unique ID of the service update"""

    service_update_release_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ServiceUpdateReleaseDate")
    """The date when the service update is initially available"""

    service_update_end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ServiceUpdateEndDate")
    """The date after which the service update is no longer available"""

    service_update_severity: Optional[ServiceUpdateSeverityOrStr] = Field(default=UNSET, alias="ServiceUpdateSeverity")
    """The severity of the service update"""

    service_update_recommended_apply_by_date: Optional[RFC3339DateTime] = Field(
        default=UNSET, alias="ServiceUpdateRecommendedApplyByDate"
    )
    """The recommendend date to apply the service update in order to ensure compliance. For information on compliance,
    see Self-Service Security Updates for Compliance."""

    service_update_status: Optional[ServiceUpdateStatusServiceUpdateOrStr] = Field(
        default=UNSET, alias="ServiceUpdateStatus"
    )
    """The status of the service update"""

    service_update_description: Optional[str] = Field(default=UNSET, alias="ServiceUpdateDescription")
    """Provides details of the service update"""

    service_update_type: Optional[ServiceUpdateTypeOrStr] = Field(default=UNSET, alias="ServiceUpdateType")
    """Reflects the nature of the service update"""

    engine: Optional[str] = Field(default=UNSET, alias="Engine")
    """The Elasticache engine to which the update applies. Either Valkey, Redis OSS or Memcached."""

    engine_version: Optional[str] = Field(default=UNSET, alias="EngineVersion")
    """The Elasticache engine version to which the update applies. Either Valkey, Redis OSS or Memcached engine
    version."""

    auto_update_after_recommended_apply_by_date: Optional[bool] = Field(
        default=UNSET, alias="AutoUpdateAfterRecommendedApplyByDate"
    )
    """Indicates whether the service update will be automatically applied once the recommended apply-by date has
    expired."""

    estimated_update_time: Optional[str] = Field(default=UNSET, alias="EstimatedUpdateTime")
    """The estimated length of time the service update will take"""


class ServiceUpdateDict(TypedDict):
    service_update_name: NotRequired[str]
    service_update_release_date: NotRequired[RFC3339DateTime]
    service_update_end_date: NotRequired[RFC3339DateTime]
    service_update_severity: NotRequired[ServiceUpdateSeverityOrStr]
    service_update_recommended_apply_by_date: NotRequired[RFC3339DateTime]
    service_update_status: NotRequired[ServiceUpdateStatusServiceUpdateOrStr]
    service_update_description: NotRequired[str]
    service_update_type: NotRequired[ServiceUpdateTypeOrStr]
    engine: NotRequired[str]
    engine_version: NotRequired[str]
    auto_update_after_recommended_apply_by_date: NotRequired[bool]
    estimated_update_time: NotRequired[str]
