from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_details import DestinationDetails, DestinationDetailsDict
from .enums.destination_type_log_delivery_configuration_request import (
    DestinationTypeLogDeliveryConfigurationRequestOrStr,
)
from .enums.log_format_log_delivery_configuration_request import LogFormatLogDeliveryConfigurationRequestOrStr
from .enums.log_type import LogTypeOrStr


class LogDeliveryConfigurationRequest(SdkBaseModel):
    log_type: Optional[LogTypeOrStr] = Field(default=UNSET, alias="LogType")
    """Refers to slow-log or engine-log.."""

    destination_type: Optional[DestinationTypeLogDeliveryConfigurationRequestOrStr] = Field(
        default=UNSET, alias="DestinationType"
    )
    """Specify either cloudwatch-logs or kinesis-firehose as the destination type."""

    destination_details: Optional[DestinationDetails] = Field(default=UNSET, alias="DestinationDetails")
    log_format: Optional[LogFormatLogDeliveryConfigurationRequestOrStr] = Field(default=UNSET, alias="LogFormat")
    """Specifies either JSON or TEXT"""

    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specify if log delivery is enabled. Default true."""


class LogDeliveryConfigurationRequestDict(TypedDict):
    log_type: NotRequired[LogTypeOrStr]
    destination_type: NotRequired[DestinationTypeLogDeliveryConfigurationRequestOrStr]
    destination_details: NotRequired[DestinationDetailsDict]
    log_format: NotRequired[LogFormatLogDeliveryConfigurationRequestOrStr]
    enabled: NotRequired[bool]
