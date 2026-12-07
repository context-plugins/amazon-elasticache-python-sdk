from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_details import DestinationDetails, DestinationDetailsDict
from .enums.destination_type_pending_log_delivery_configuration import (
    DestinationTypePendingLogDeliveryConfigurationOrStr,
)
from .enums.log_format_pending_log_delivery_configuration import LogFormatPendingLogDeliveryConfigurationOrStr
from .enums.log_type_pending_log_delivery_configuration import LogTypePendingLogDeliveryConfigurationOrStr


class PendingLogDeliveryConfigurationAmazonElastiCacheMigrationApi(SdkBaseModel):
    log_type: Optional[LogTypePendingLogDeliveryConfigurationOrStr] = Field(default=UNSET, alias="LogType")
    """Refers to slow-log or engine-log.."""

    destination_type: Optional[DestinationTypePendingLogDeliveryConfigurationOrStr] = Field(
        default=UNSET, alias="DestinationType"
    )
    """Returns the destination type, either CloudWatch Logs or Kinesis Data Firehose."""

    destination_details: Optional[DestinationDetails] = Field(default=UNSET, alias="DestinationDetails")
    log_format: Optional[LogFormatPendingLogDeliveryConfigurationOrStr] = Field(default=UNSET, alias="LogFormat")
    """Returns the log format, either JSON or TEXT"""


class PendingLogDeliveryConfigurationAmazonElastiCacheMigrationApiDict(TypedDict):
    log_type: NotRequired[LogTypePendingLogDeliveryConfigurationOrStr]
    destination_type: NotRequired[DestinationTypePendingLogDeliveryConfigurationOrStr]
    destination_details: NotRequired[DestinationDetailsDict]
    log_format: NotRequired[LogFormatPendingLogDeliveryConfigurationOrStr]
