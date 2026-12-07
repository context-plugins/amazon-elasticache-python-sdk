from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .destination_details import DestinationDetails, DestinationDetailsDict
from .enums.destination_type_log_delivery_configuration import DestinationTypeLogDeliveryConfigurationOrStr
from .enums.log_format_log_delivery_configuration import LogFormatLogDeliveryConfigurationOrStr
from .enums.log_type_log_delivery_configuration import LogTypeLogDeliveryConfigurationOrStr
from .enums.status import StatusOrStr


class LogDeliveryConfiguration(SdkBaseModel):
    log_type: Optional[LogTypeLogDeliveryConfigurationOrStr] = Field(default=UNSET, alias="LogType")
    """Refers to slow-log or engine-log."""

    destination_type: Optional[DestinationTypeLogDeliveryConfigurationOrStr] = Field(
        default=UNSET, alias="DestinationType"
    )
    """Returns the destination type, either cloudwatch-logs or kinesis-firehose."""

    destination_details: Optional[DestinationDetails] = Field(default=UNSET, alias="DestinationDetails")
    log_format: Optional[LogFormatLogDeliveryConfigurationOrStr] = Field(default=UNSET, alias="LogFormat")
    """Returns the log format, either JSON or TEXT."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """Returns the log delivery configuration status. Values are one of enabling | disabling | modifying | active |
    error"""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """Returns an error message for the log delivery configuration."""


class LogDeliveryConfigurationDict(TypedDict):
    log_type: NotRequired[LogTypeLogDeliveryConfigurationOrStr]
    destination_type: NotRequired[DestinationTypeLogDeliveryConfigurationOrStr]
    destination_details: NotRequired[DestinationDetailsDict]
    log_format: NotRequired[LogFormatLogDeliveryConfigurationOrStr]
    status: NotRequired[StatusOrStr]
    message: NotRequired[str]
